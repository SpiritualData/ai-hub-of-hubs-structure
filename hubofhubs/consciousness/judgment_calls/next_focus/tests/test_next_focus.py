"""Choose first, apply second: each rule checked in code with a scripted model."""
import dataclasses
import json
import random
import re

import pytest

from hubofhubs.consciousness.judgment_calls.next_focus.choosing import CompareThenRecommend
from hubofhubs.consciousness.judgment_calls.next_focus.options import reason_for_esoi
from hubofhubs.consciousness.judgment_calls.next_focus.types import Choice
from hubofhubs.consciousness.judgment_calls.next_question.choosing import WorthLessTheInterruption

ARM = CompareThenRecommend(WorthLessTheInterruption(), width=1)
NOW = "2026-01-15T09:00:00+00:00"
WORTH = {"Mulch the beds": 4, "Water at dawn": 3, "Prune the roses": 2, "Ask a neighbour to help": 2, "Repaint the shed": 0}


class Model:
    """Answers each small question from the words in it, never from their place."""

    def __init__(self, worth=WORTH, same=(), holds=True, within="yes", first_place=False, question=False):
        self.worth, self.same, self.holds, self.within, self.first_place, self.question, self.prompts = dict(worth), same, holds, within, first_place, question, []

    def value(self, text):
        return self.worth.get(text, 1)

    def __call__(self, prompt):
        self.prompts.append(prompt)
        if "Name ONE" in prompt:
            return '{"option": ""}'
        if "Which of them are the same action" in prompt:
            lines = dict((t, int(n)) for n, t in re.findall(r"^(\d+)\. (.*)$", prompt, re.M))
            return json.dumps({"same": [[lines[a], lines[b]] for a, b in self.same if a in lines and b in lines]})
        if prompt.startswith("First: "):
            a, b = re.findall(r"^(?:First|Second): (.*)$", prompt, re.M)[:2]
            return json.dumps({"same": (a, b) in self.same or (b, a) in self.same})
        if "A suggestion:" in prompt:
            return json.dumps({"needs": "a drip shop" if "drip hose" in prompt.split("A suggestion:")[1] else ""})
        if "can_do_now" in prompt:
            return json.dumps({"can_do_now": True, "helps": self.value(re.search(r"could do next: (.*)", prompt).group(1)), "group": "do it"})
        if '"better"' in prompt:
            one, two = re.findall(r"^[12]\. (.*)$", prompt, re.M)
            if self.first_place:
                return '{"better": 1}'
            return json.dumps({"better": 1 if self.value(one) > self.value(two) else 2 if self.value(two) > self.value(one) else 0})
        if "why_second" in prompt:
            return '{"why": "It keeps the soil wet longest.", "why_second": "It only helps for a day."}'
        if "nearly equal" in prompt:
            return json.dumps({"question": "Is there a tap near the beds?" if self.question else "", "if_yes": 1, "if_no": 2})
        if "no longer holds" in prompt:
            return json.dumps({"holds": self.holds, "what": "the drought ended"})
        if "stay within that limit" in prompt:
            return json.dumps({"within": self.within})
        if "OPEN INPUTS" in prompt:
            return json.dumps({"inputs": [{"name": "application_answer", "suggested_value": "Two bags on Saturday"}]})
        if "already decided" in prompt:
            return json.dumps({"decided": True, "quote": "I will prune", "what": "Prune the roses"})
        if "bring it back" in prompt:
            return '{"happened": false}'
        raise AssertionError(prompt)


def step(name, **more):
    return {"solution_id": name.split()[0].lower(), "name": name, "question": f"How will you {name.lower()}?", "inputs": [{"name": "how", "question": "How?", "leads": True}], "has_metric": True,
            "has_last_milestone": True, "carried_out": True, "milestones": [{"key": "m", "sentence": "roses bloom", "measured": True}], **more}


def situation(*names):
    return {"now": NOW, "intents": [{"intent_id": "garden", "name": "A garden that lasts the summer", "solutions": [step(n) for n in names]}]}


SITUATION = situation("Repaint the shed", "Prune the roses", "Water at dawn")
DRAFTS = ["Mulch the beds", "Ask a neighbour to help"]


def run(model=None, **more):
    return ARM.focus(more.pop("situation", SITUATION), now=NOW, invited=True, ask=model or Model(), options=more.pop("options", DRAFTS), **more)


def texts(rows):
    return [o.text for o in rows]


def test_one_recommendation_with_reason_runner_up_count_and_the_rest():
    got = run()
    rec = got.recommendation
    assert rec.option.text == "Mulch the beds" and rec.runner_up.text == "Water at dawn" and rec.compared == 4
    assert rec.reason and rec.runner_up_reason and len(rec.best) == 3 and rec.more == 2 and rec.question is None
    assert len(got.record.options) == 5 and got.apply is None and got.record.choice is None
    assert "Compared with 4 other options" in ARM.show(got) and "You choose." in ARM.show(got)


def test_the_order_given_never_changes_the_result():
    wanted = run().recommendation
    library = [{"id": f"s{n}", "name": name, "purpose": "Keep a garden watered"} for n, name in enumerate(["Lay a drip hose", "Collect rain"])]
    for seed in range(5):
        shuffle = random.Random(seed)
        names, drafts, entries = ["Repaint the shed", "Prune the roses", "Water at dawn"], list(DRAFTS), list(library)
        for row in (names, drafts, entries):
            shuffle.shuffle(row)
        got = run(situation=situation(*names), options=drafts, library=entries).recommendation
        assert got.option.id == wanted.option.id and got.runner_up.id == wanted.runner_up.id
        assert [o.id for o in got.best] == [o.id for o in run(library=library).recommendation.best]


def test_a_model_that_likes_the_first_place_cannot_decide():
    got = run(Model(first_place=True))
    assert got.recommendation.option.text == "Mulch the beds"
    assert run(Model(first_place=True), options=DRAFTS[::-1]).recommendation == got.recommendation


def test_a_stronger_option_outside_the_strongest_few_still_wins():
    worth = {**{f"Plan number {n}": 1 for n in range(5)}, "Dig a pond": 1}

    class Late(Model):
        def __call__(self, prompt):
            if "can_do_now" in prompt and "Dig a pond" in prompt:
                return '{"can_do_now": true, "helps": 0}'
            return super().__call__(prompt)

    model = Late({**worth, "Dig a pond": 9})
    got = run(model, situation={"now": NOW}, options=[f"Plan number {n}" for n in range(5)] + ["Dig a pond"])
    assert got.recommendation.option.text == "Dig a pond"


def test_what_rests_on_something_nobody_said_never_comes_first():
    library = [{"id": "s1", "name": "Fit a drip hose", "purpose": "A garden watered through the summer"}, {"id": "s2", "name": "Learn a card trick", "purpose": "Entertain friends"}]
    got = run(Model({**WORTH, "Fit a drip hose": 9}), library=library)
    assert got.recommendation.option.text == "Mulch the beds" and next(o for o in got.record.options if o.text == "Fit a drip hose").assumes == "a drip shop"


def test_repeats_are_merged_and_only_when_the_pair_is_confirmed():
    model = Model(same=[("Mulch the beds", "Put mulch on the beds")])
    got = run(model, options=DRAFTS + ["Put mulch on the beds"])
    kept = got.record.options
    assert len(kept) == 5 and next(o for o in kept if o.also).also


def test_the_question_only_when_the_two_are_close_and_an_answer_changes_the_choice():
    close = {**WORTH, "Water at dawn": 4}
    asked = run(Model(close, question=True)).recommendation.question
    assert asked.question.endswith("?") and asked.if_yes != asked.if_no
    model = Model(question=True)
    assert run(model).recommendation.question is None and not any("nearly equal" in p for p in model.prompts)


def test_nobody_chooses_for_the_owner_and_the_choice_needs_their_words():
    got = run()
    second = got.recommendation.runner_up
    assert not ARM.choose(got.record, second.id, "").ok and not ARM.choose(got.record, "nope", "yes").ok
    done = ARM.choose(dataclasses.asdict(got.record), second.id, "the second one", NOW, ask=Model())
    assert done.record.choice == Choice(second.id, "the second one", NOW)
    assert done.apply.option.id == second.id and done.apply.draft.certainty is None
    assert "Mulch" not in json.dumps(dataclasses.asdict(done.apply))


@pytest.mark.parametrize("handed,within,by", [({"words": "you pick", "limits": ["costs nothing"]}, "yes", "ai"), ({"words": "you pick", "limits": ["costs nothing"]}, "unsure", None),
                                              ({"limits": ["costs nothing"]}, "yes", None), ({"words": "you pick"}, "yes", None),
                                              ({"words": "you pick", "max_minutes": 5}, "yes", None)])
def test_ai_chooses_only_when_handed_over_within_stated_limits(handed, within, by):
    got = run(Model(within=within), handed=handed)
    assert (got.record.choice.by if got.record.choice else None) == by and bool(got.apply) == bool(by)


def chosen():
    got = run()
    return ARM.choose(got.record, got.recommendation.option.id, "yes, mulch", NOW).record


def test_the_reason_of_a_choice_is_kept_and_told_to_later_comparing():
    got = run()
    top = got.recommendation.option.id
    assert ARM.choose(got.record, top, "yes", NOW).record.choice.reason_by == "ai"
    own = ARM.choose(got.record, top, "yes", NOW, reason="because straw is free").record
    assert (own.choice.reason, own.choice.reason_by) == ("because straw is free", "owner") and "straw is free" in run(record=own).standing.why
    model = Model({**WORTH, "Fit a drip hose": 9})
    run(model, record=own, options=DRAFTS + ["Fit a drip hose"])
    assert any("their own reason): because straw is free" in p for p in model.prompts)
    assert reason_for_esoi(own.choice) == {"reason": "because straw is free", "by": "owner"}
    elsewhere = Model()
    run(elsewhere, reasons=["I pick what costs nothing"])
    assert any("elsewhere: I pick what costs nothing" in p for p in elsewhere.prompts)


def test_asked_again_it_says_why_and_calls_no_model():
    model = Model()
    got = run(model, record=chosen())
    assert got.recommendation is None and "yes, mulch" in got.standing.why and not got.standing.would_beat and model.prompts == []


def test_a_new_option_is_shown_only_when_it_would_beat_the_choice():
    weaker = run(Model(), record=chosen(), options=DRAFTS + ["Sweep the path"])
    assert weaker.standing.would_beat == () and weaker.standing.option.text == "Mulch the beds"
    stronger = run(Model({**WORTH, "Fit a drip hose": 9}), record=chosen(), options=DRAFTS + ["Fit a drip hose"])
    assert texts(stronger.standing.would_beat) == ["Fit a drip hose"] and stronger.record.choice.words == "yes, mulch"


def test_a_choice_that_no_longer_holds_is_opened_again_and_says_why():
    got = run(Model(holds=False), record=chosen(), about="It has rained all week.")
    assert got.again == "Your choice from 2026-01-15 no longer holds: the drought ended." and got.recommendation


def test_one_option_or_what_they_said_they_will_do_goes_straight_to_apply():
    model = Model()
    alone = ARM.focus({"now": NOW}, now=NOW, invited=True, ask=model, options=["Mulch the beds"], ideas=False)
    assert alone.apply.option.text == "Mulch the beds" and alone.recommendation is None and not any('"better"' in p for p in model.prompts)
    said = run(said_words="I will prune the roses on Sunday")
    assert said.apply.option.text == "Prune the roses" and said.record.choice.words == "I will prune the roses on Sunday"
    assert not any('"better"' in p for p in model.prompts) and said.apply.draft.answer


def test_nothing_to_offer_states_what_is_known():
    got = ARM.focus({"now": NOW, "intents": [{"intent_id": "g", "name": "A garden"}]}, now=NOW, invited=True)
    assert got.recommendation is None or got.known
    empty = ARM.focus({"now": NOW}, now=NOW, invited=True)
    assert "no intent is written down" in empty.known and "nothing found" not in empty.known.lower()


def test_without_a_model_esoi_order_stands_and_says_so():
    got = ARM.focus(SITUATION, now=NOW, invited=True)
    assert got.recommendation.compared == 0 and "not compared" in got.recommendation.compared_by


def test_looking_back_and_dropping_a_way():
    record = chosen()
    assert ARM.look_back(record, worked=False, right=True).next == "try_another_way_of_it"
    wrong = ARM.look_back(record, worked=False, right=False, words="too costly", now=NOW)
    assert wrong.next == "choose_again" and "no longer holds: too costly" in run(record=wrong.record).again
    chosen_id = record.choice.option_id
    refused = ARM.drop_way(record, chosen_id, "one bag", "", "")
    assert not refused.ok and "over which range" in refused.error and "bring it back" in refused.error
    dropped = ARM.drop_way(record, chosen_id, "one bag", "two weeks", "mulch is free again").record
    got = run(record=dropped)
    assert "Mulch the beds" not in texts(got.record.options) and got.recommendation.option.text == "Water at dawn"


def test_it_may_stay_quiet_and_then_compares_nothing():
    history = ARM.learned({}, "x", "answer", "answered", NOW)
    model = Model()
    got = ARM.focus(SITUATION, history, NOW, False, model)
    assert got.candidate is None and got.quiet == "answered_today" and model.prompts == []


def test_it_runs_by_its_id():
    import hubofhubs
    got = hubofhubs.run("understand-next-focus", {"situation": SITUATION, "now": NOW, "invited": True})
    assert got.candidate is not None and got.recommendation
