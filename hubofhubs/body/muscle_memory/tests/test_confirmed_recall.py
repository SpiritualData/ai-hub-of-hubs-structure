"""Candidates are pooled from every arm and only a model's confirmation recalls one; nothing is offered unconfirmed."""
from hubofhubs.body.muscle_memory.confirmed_recall import ConfirmedRecall
from hubofhubs.body.muscle_memory.labeled_examples import confirm_by_model


class Fixed:
    def __init__(self, names):
        self.names = names

    def recall(self, request, limit=3):
        return [{"name": name, "when": f"what {name} is for", "why": "proposed"} for name in self.names]


class Broken:
    def recall(self, request, limit=3):
        raise RuntimeError("down")


def arm(reply, arms=None):
    return ConfirmedRecall(arms if arms is not None else [Fixed(["read_day"]), Fixed(["add_item", "read_day"])], confirm_by_model(lambda prompt: reply))


def test_the_confirmed_candidate_is_recalled_from_the_pool_of_every_arm():
    seen = []
    pooled = ConfirmedRecall([Fixed(["read_day"]), Broken(), Fixed(["add_item", "read_day"])],
                             lambda request, candidates: seen.append([c["name"] for c in candidates]) or "add_item")
    assert [row["name"] for row in pooled.recall("pencil in a walk")] == ["add_item"]
    assert seen == [["read_day", "add_item"]]          # one row per operation, a failing arm contributes nothing


def test_none_confirmed_or_no_confirmation_recalls_nothing():
    assert arm('{"operation": "", "confidence": 0.99}').recall("tell me a story") == []
    assert arm('{"operation": "read_day", "confidence": 0.3}').recall("what is on today") == []
    assert ConfirmedRecall([Fixed(["read_day"])], None).recall("what is on today") == []     # never an unconfirmed offer
    assert arm('{"operation": "read_day", "confidence": 0.9}', arms=[]).recall("what is on today") == []


def test_a_confirmation_that_raises_recalls_nothing():
    def boom(request, candidates):
        raise RuntimeError("down")
    assert ConfirmedRecall([Fixed(["read_day"])], boom).recall("what is on today") == []
