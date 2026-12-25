"""The store fence over a vector store reads no environment: the consumer's choices arrive as arguments (offline)."""
from types import SimpleNamespace

from hubofhubs.body.internal_context.card_store.card_store_fence import StoreFencedVectorStore
from hubofhubs.body.internal_context.card_store.context_store_cards import CardsMixin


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


def test_a_card_asked_for_by_name_is_held_to_the_scope_of_the_turn_as_a_found_one_is():
    cards = {"mine": {"name": "Roof", "scope_tags": ["quest:roof"]}, "open": {"name": "Town"}}
    store = SimpleNamespace(_repo=SimpleNamespace(read=cards.get), _render_card_content=lambda card, seen: ["what it says"])

    def shown(card_id, *tags):
        return CardsMixin.render_card(store, card_id, meta={"scope_tags": list(tags)})
    assert "what it says" in shown("mine", "quest:roof") and "what it says" in shown("mine")
    assert shown("mine", "quest:garden") is None and "Town" in shown("open", "quest:garden")
