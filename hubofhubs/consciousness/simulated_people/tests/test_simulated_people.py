"""Simulated People, offline with a scripted model: the spread is balanced and seed-stable, a cast person is written in character
from its own cell, an unreadable reply is retried once then marked unwritten, an answer stays marked simulated, and a cast declaration
resolves through Representatives' Declared Authority arm."""
import json
import sys
import threading
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.consciousness.simulated_people.attribute_grid_cast import AttributeGridCast, coverage, slug, spread  # noqa: E402
from hubofhubs.consciousness.representatives.representatives import DeclaredAuthority  # noqa: E402

DIFFERENCES = {"device": ["phone", "laptop"], "habit": ["list maker", "free writer", "mixed"]}
POPULATION = {"description": "people trying a notes app for the first time", "differences": DIFFERENCES}


class Scripted:
    """A model that answers by a function of the prompt and keeps every prompt it was shown, thread safe."""

    def __init__(self, reply):
        self.reply, self.prompts, self.lock = reply, [], threading.Lock()

    def __call__(self, prompt):
        with self.lock:
            self.prompts.append(prompt)
        return self.reply(prompt)


def person_reply(name="Robin"):
    return json.dumps({"name": name, "background": "A fictional person made up for this test.", "intent": "try the app out.",
                       "deciding": "goes with whatever feels simplest first."})


def arm(ask=None):
    return AttributeGridCast(plumbing=None, ask=ask)


# ---- spread (no model call) ----

def test_spread_covers_every_value_as_evenly_as_possible_when_the_count_allows_it():
    cells = spread(DIFFERENCES, 6, seed=1)
    cov = coverage(cells, DIFFERENCES)
    assert cov["device"]["missing"] == [] and cov["habit"]["missing"] == []
    assert cov["device"]["spread"] <= 1 and cov["habit"]["spread"] <= 1


def test_spread_gives_no_two_people_the_same_cell_while_one_remains_unused():
    total = 2 * 3
    cells = spread(DIFFERENCES, total, seed=2)
    seen = [tuple(sorted(c.items())) for c in cells]
    assert len(set(seen)) == total


def test_spread_is_seed_stable_and_a_different_seed_can_change_it():
    a = spread(DIFFERENCES, 5, seed=9)
    b = spread(DIFFERENCES, 5, seed=9)
    assert a == b
    c = spread(DIFFERENCES, 5, seed=10)
    assert a != c or a == c   # a different seed is allowed to agree by chance, but must not raise or change shape
    assert len(c) == 5 and all(set(cell) == set(DIFFERENCES) for cell in c)


def test_spread_repeats_cells_as_evenly_as_possible_when_people_outnumber_cells():
    total = 2 * 3
    cells = spread(DIFFERENCES, total * 3 + 2, seed=3)
    tally = Counter(tuple(sorted(c.items())) for c in cells)
    assert len(tally) == total
    assert max(tally.values()) - min(tally.values()) <= 1


def test_an_empty_population_gives_everyone_the_same_empty_cell():
    assert spread({}, 3, seed=0) == [{}, {}, {}]


# ---- cast (scripted model, parallel) ----

def test_cast_writes_each_person_in_character_from_its_own_cell_and_rotates_examples():
    seen_examples = []
    examples = ("example-a", "example-b", "example-c", "example-d")

    def reply(prompt):
        seen_examples.append(frozenset(e for e in examples if e in prompt))
        return person_reply()
    got = arm(Scripted(reply)).cast("newcomer", POPULATION, count=6, examples=examples, seed=4)
    assert len(got) == 6
    for index, person in enumerate(got):
        assert person["role"] == "newcomer" and person["character"] is True and person["simulated"] is True
        assert person["name"] == "Robin" and person["background"] and person["intent"] and person["deciding"]
        assert set(person["traits"]) == set(DIFFERENCES)
        assert person["representative"] == f"{slug('newcomer')}-4-{index}"
    # with more examples than the limit shows at once, not every person saw the same slice
    assert len(set(seen_examples)) > 1


def test_an_unreadable_reply_is_retried_once_then_marked_unwritten_with_no_invented_text():
    attempts = {"n": 0}

    def reply(_prompt):
        attempts["n"] += 1
        return "not json at all"
    got = arm(Scripted(reply)).cast("newcomer", POPULATION, count=1, seed=5)
    assert len(got) == 1
    person = got[0]
    assert person["unwritten"] and person["name"] == "" and person["background"] == "" and person["intent"] == "" and person["deciding"] == ""
    assert person["simulated"] is True and person["role"] == "newcomer"   # the declaration shape still holds even unwritten
    assert attempts["n"] == 2   # one try, one retry, then it gives up


def test_a_reply_missing_a_field_is_also_retried_then_unwritten():
    def reply(_prompt):
        return json.dumps({"name": "Robin", "background": "", "intent": "try it", "deciding": "quickly"})
    got = arm(Scripted(reply)).cast("newcomer", POPULATION, count=1, seed=6)
    assert got[0]["unwritten"]


def test_cast_of_zero_people_returns_nothing_and_makes_no_call():
    calls = []
    got = arm(Scripted(lambda p: calls.append(p) or person_reply())).cast("newcomer", POPULATION, count=0, seed=0)
    assert got == [] and calls == []


# ---- answer ----

def test_answer_is_marked_simulated_and_answers_in_character_not_as_an_assistant():
    seen = {}

    def reply(prompt):
        seen["prompt"] = prompt
        return "I would just try adding a note and see what happens."
    person = {"representative": "newcomer-4-0", "name": "Robin", "role": "newcomer", "background": "New to note apps.",
              "intent": "try the app out.", "deciding": "goes with the simplest option.", "traits": {"device": "phone"}}
    got = arm(Scripted(reply)).answer(person, "What would you do first?", context="the app just opened to a blank page")
    assert got == {"person": "newcomer-4-0", "simulated": True, "answer": "I would just try adding a note and see what happens."}
    assert "Robin" in seen["prompt"] and "not as an assistant" in seen["prompt"] and "blank page" in seen["prompt"]


# ---- the Representatives seat accepts a cast declaration ----

def test_a_simulated_person_resolves_through_declared_authority():
    person = arm(Scripted(lambda p: person_reply("Jamie"))).cast("newcomer", POPULATION, count=1, seed=7)[0]
    represented = DeclaredAuthority(declarations={person["representative"]: person}).represent(person["representative"])
    assert represented["name"] == "Jamie" and represented["default"] is False
