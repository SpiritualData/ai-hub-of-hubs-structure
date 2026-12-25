"""The guide sections that answer a question are read by number; no usable reply is no choice."""
from hubofhubs.api import sections_that_answer

LINES = ["Calendar > Connect", "Sharing > Share with others", "Plans > Prices"]


def test_the_choice_is_read_by_number_in_the_order_given():
    prompts = []
    got = sections_that_answer("can my wife see it?", LINES, lambda p: prompts.append(p) or '{"sections": [2, 9, 2, 1], "outside": false}', scope="answers questions", conversation="earlier words")
    assert got.sections == [1, 0] and got.outside is False
    assert "2. Sharing > Share with others" in prompts[0] and "answers questions" in prompts[0] and "earlier words" in prompts[0]


def test_an_outside_request_with_no_section():
    got = sections_that_answer("write my essay", LINES, lambda p: '{"sections": [], "outside": true}', scope="answers questions")
    assert got.sections == [] and got.outside is True


def test_no_usable_reply_is_no_choice():
    def down(prompt):
        raise RuntimeError("down")
    for ask in (None, down, lambda p: "I think 2", lambda p: '{"sections": [1]}'):
        assert sections_that_answer("hello", LINES, ask, scope="x") is None
    assert sections_that_answer(" ", LINES, lambda p: '{"sections": [1], "outside": false}', scope="x") is None
