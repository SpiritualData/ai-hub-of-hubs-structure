"""An operation, a passage and a receipt can only be stated in ways a reader can rely on."""
import pytest

from hubofhubs.api import Operation, Passage, Receipt, SystemOperating


def test_an_operation_that_is_not_open_says_why_and_a_call_is_told_what_it_lacks():
    with pytest.raises(ValueError):
        Operation("run_script", "A script is run.", effect="hands_on", open=False)
    entries = Operation("read_entries", "The entries of a collection are read.", inputs={"required": ["collection_id"]})
    assert entries.missing({"max": 7}) == ("collection_id",) and entries.missing({"collection_id": "c1"}) == ()


def test_a_change_says_what_is_now_so_and_a_failure_says_why():
    for state, extra in (("done", {}), ("failed", {}), ("waiting", {})):
        with pytest.raises(ValueError):
            Receipt("add_field", state, effect="changes", **extra)
    assert Receipt("add_field", "done", effect="changes", said="Run Log has a text field Weather.").said


def test_a_read_that_gave_five_of_seven_is_partial():
    five = tuple(Passage(str(i)) for i in range(5))
    assert Receipt("read_entries", "done", passages=five, total=7).partial and not Receipt("read_entries", "done", passages=five, total=5).partial


def test_a_system_is_any_object_with_the_two_calls():
    class Notes:
        def offered(self, request="", person="", subject=""):
            return [Operation("add_note", "A note is kept.", effect="adds")]

        def carry_out(self, name, inputs, person="", subject=""):
            return Receipt(name, "refused", why="not declared")
    assert isinstance(Notes(), SystemOperating)
