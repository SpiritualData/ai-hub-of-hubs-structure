"""Which listed items a message says are done is read by number; an unreadable reply means none."""
from hubofhubs.intelligence.critical_thinking.goal_completion.said_done import said_done

ITEMS = ["Order wax and wicks", "Run ten interviews"]


def test_the_items_named_by_number_are_the_ones_said_done():
    seen = []
    assert said_done("I ordered the wax", ITEMS, lambda p: seen.append(p) or "The first.\n1") == [0]
    assert "1. Order wax and wicks" in seen[0] and "I ordered the wax" in seen[0]


def test_anything_but_a_list_of_known_numbers_is_nothing_done():
    def broken(prompt):
        raise RuntimeError("down")
    for ask in (lambda p: "NONE", lambda p: "Item 1 looks done", lambda p: "7", lambda p: "", broken, None):
        assert said_done("I ordered the wax", ITEMS, ask) == []
