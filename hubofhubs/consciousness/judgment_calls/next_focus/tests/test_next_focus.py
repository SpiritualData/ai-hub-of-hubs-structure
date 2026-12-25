"""The judgement of choosing what to do next, on ESOI's acts, each rule checked in code with a scripted model."""
import json
import random
import re

import pytest

import hubofhubs
from hubofhubs.consciousness.judgment_calls.next_focus.choosing import CompareThenRecommend

ARM = CompareThenRecommend(width=1)
WORTH = {"Mulch the beds": 4, "Water at dawn": 3, "Prune the roses": 2, "Repaint the shed": 0}


def act(kind="compare-options", texts=tuple(WORTH), **more):
    return {"kind": kind, "options": [{"id": t.lower().replace(" ", "-"), "value": t, "kind": "line", "number": n} for n, t in enumerate(texts, 1)], **more}


class Model:
    """Answers each small question from the words in it, never from their place."""

    def __init__(self, idea="", within="yes", same=()):
        self.idea, self.within, self.same, self.prompts = idea, within, same, []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        if "Name ONE" in prompt:
            return json.dumps({"option": self.idea})
        if "Which of them are the same action" in prompt:
            lines = dict((t, int(n)) for n, t in re.findall(r"^(\d+)\. (.*)$", prompt, re.M))
            return json.dumps({"same": [[lines[a], lines[b]] for a, b in self.same if a in lines and b in lines]})
        if prompt.startswith("First: "):
            a, b = re.findall(r"^(?:First|Second): (.*)$", prompt, re.M)[:2]
            return json.dumps({"same": (a, b) in self.same or (b, a) in self.same})
        if "A suggestion:" in prompt:
            return '{"needs": ""}'
        if "can_do_now" in prompt:
            return json.dumps({"can_do_now": True, "helps": WORTH.get(re.search(r"could do next: (.*)", prompt).group(1), 1), "group": "do it"})
        if '"better"' in prompt:
            one, two = re.findall(r"^[12]\. (.*)$", prompt, re.M)
            return json.dumps({"better": 1 if WORTH.get(one, 1) > WORTH.get(two, 1) else 2 if WORTH.get(two, 1) > WORTH.get(one, 1) else 0})
        if "first_if" in prompt:
            return '{"why": "It keeps the soil wet longest.", "first_if": "it rains all week"}'
        if "stay within that limit" in prompt:
            return json.dumps({"within": self.within})
        return "{}"


def test_the_best_few_are_given_in_order_with_why_and_what_would_change_it():
    given = ARM.focus(act(), Model(), "They grow vegetables.")
    order = given["compare"]
    assert order[0] == {"option": "mulch-the-beds", "why": "It keeps the soil wet longest."} and order[1]["option"] == "water-at-dawn"
    assert all(o["first_if"] == "it rains all week" for o in order[1:]) and "options" not in given and "choose" not in given


def test_the_order_the_options_arrive_in_does_not_decide():
    texts = list(WORTH)
    random.Random(3).shuffle(texts)
    assert ARM.focus(act(texts=texts), Model(), "")["compare"] == ARM.focus(act(), Model(), "")["compare"]


def test_a_new_idea_is_brought_by_its_words_and_a_repeat_of_one_held_is_not():
    new = ARM.focus(act(), Model(idea="Ask a neighbour to help"), "")
    assert new["options"] == [{"answer": "Ask a neighbour to help"}]
    assert "options" not in ARM.focus(act(), Model(idea="Cover the soil with mulch", same=(("Mulch the beds", "Cover the soil with mulch"),)), "")


def test_what_was_chosen_is_placed_against_what_is_new():
    held = act(to_compare=["mulch-the-beds", "repaint-the-shed"])
    held["options"][3]["chosen"] = True
    order = ARM.focus(held, Model(), "")["compare"]
    assert [o["option"] for o in order] == ["mulch-the-beds", "repaint-the-shed"]


def test_without_a_model_nothing_is_claimed_to_have_been_compared():
    assert ARM.focus(act()) == {}


@pytest.mark.parametrize("limits,within,chosen", [("as long as it costs nothing", "yes", {"choose": "mulch-the-beds"}), ("as long as it costs nothing", "unsure", {}), ("", "yes", {})])
def test_a_handed_choice_is_the_first_option_and_only_within_the_limits(limits, within, chosen):
    assert ARM.focus(act("choose-option", limits=limits), Model(within=within)) == chosen


def test_the_hubs_one_front_door_runs_it():
    assert hubofhubs.run("understand-next-focus", {"act": act()}) == {}
