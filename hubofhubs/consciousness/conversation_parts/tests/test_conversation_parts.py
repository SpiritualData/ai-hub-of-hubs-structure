"""Give each participant a part in a conversation: every presence of humans and AIs through the one rule, with judgements scripted (no model)."""
import asyncio
from dataclasses import replace

import pytest

from hubofhubs.consciousness.conversation_parts.follow_up import EarlierMessage, follow_up_judge, just_answered
from hubofhubs.consciousness.conversation_parts.addressing import (IS_IT_A_REQUEST, WHICH_ARE_RELEVANT, WHICH_ONE_FITS, whom_it_is_for, whom_it_is_for_awaited)
from hubofhubs.consciousness.conversation_parts.naming import speaker_label, speaker_names
from hubofhubs.consciousness.conversation_parts.participants import Conversation, ConversationMessage, Participant
from hubofhubs.consciousness.conversation_parts.parting import OneRuleForEveryChat

ANN, BEN = Participant("ann", "Ann"), Participant("ben", "Ben")
ANNS = Participant("ai-ann", "Ann", "AI", acts_for="ann", area="Ann's calendar")
BENS = Participant("ai-ben", "Ben", "AI", acts_for="ben", area="budgets")
COOK = Participant("ai-cook", "Cook", "AI", area="recipes")


class Judge:
    def __init__(self, **said):
        self.said, self.asked = {k.replace("_", "-"): v for k, v in said.items()}, []

    def __call__(self, question):
        self.asked.append((question.kind, tuple(c.id for c in question.candidates)))
        return self.said.get(question.kind)


def answered(here, message, judge=None):
    return {p.id: p.because for p in whom_it_is_for(here, message, judge).parts}


def test_a_person_alone_with_one_ai_is_answered_with_no_judgement():
    judge = Judge()
    for ai in (ANNS, BENS, COOK):
        assert answered(Conversation((ANN, ai)), ConversationMessage("ann", "hi"), judge) == {ai.id: "alone"}
    assert judge.asked == []


def test_a_person_alone_with_several_ais_is_answered_by_the_one_that_fits():
    here = Conversation((ANN, ANNS, COOK))
    judge = Judge(which_one_fits="ai-cook")
    assert answered(here, ConversationMessage("ann", "What goes with rice?"), judge) == {"ai-cook": "alone"} and judge.asked == [(WHICH_ONE_FITS, ("ai-ann", "ai-cook"))]
    assert answered(here, ConversationMessage("ann", "And then?", answered_last="ai-cook")) == {"ai-cook": "alone"}      # no judge: the talk goes on with the same one
    assert answered(here, ConversationMessage("ann", "Hello"), Judge(which_one_fits="nobody")) == {"ai-ann": "alone"}
    judge = Judge()
    assert answered(here, ConversationMessage("ann", "Cook, what goes with rice?"), judge) == {"ai-cook": "alone"} and judge.asked == []


@pytest.mark.parametrize("answers, relevant, expected", [
    ("when-addressed", ["ai-cook"], {"ai-ann": "alone"}), ("when-relevant", ["ai-cook"], {"ai-cook": "relevant"}), ("when-relevant", [], {"ai-ann": "alone"}),
    ("always", [], {"ai-ann": "always", "ai-cook": "always"})])
def test_alone_the_setting_only_adds_to_the_one_answer(answers, relevant, expected):
    assert answered(Conversation((ANN, ANNS, COOK), answers), ConversationMessage("ann", "Rice?"), Judge(which_are_relevant=relevant)) == expected


@pytest.mark.parametrize("answers, expected", [
    ("when-addressed", {}), ("nonsense", {}), ("when-relevant", {"ai-cook": "relevant"}), ("always", {"ai-ben": "always", "ai-cook": "always"})])
def test_among_people_the_setting_decides_and_nobodys_own_ai_answers_them(answers, expected):
    here = Conversation((ANN, BEN, ANNS, BENS, COOK), answers)
    assert answered(here, ConversationMessage("ann", "What goes with rice?"), Judge(which_are_relevant=["ai-cook", "ai-ann"])) == expected


@pytest.mark.parametrize("message", [
    ConversationMessage("ann", "@Ben (AI) look", mentions=("ai-ben",)), ConversationMessage("ann", "@Ben (AI) look", mentions=("ben",)), ConversationMessage("ann", "look", replied_to="ai-ben"),
    ConversationMessage("ann", "look", replied_to="ben", replied_to_ai=True, replied_to_name="Ben (AI)"), ConversationMessage("ann", "Ben's AI, look")])
def test_an_ai_is_addressed_by_its_id_its_handle_a_reply_or_its_opening_name(message):
    got = whom_it_is_for(Conversation((ANN, BEN, ANNS, BENS)), message)
    assert [p.id for p in got.parts] == ["ai-ben"] and got.people == ()


def test_naming_a_person_is_not_naming_their_ai():
    here = Conversation((ANN, BEN, ANNS, BENS))
    for message in (ConversationMessage("ann", "@Ben look", mentions=("ben",)), ConversationMessage("ann", "look", replied_to="ben")):
        got = whom_it_is_for(here, message)
        assert got.parts == () and got.people == ("ben",)
    both = whom_it_is_for(here, ConversationMessage("ann", "@Ben (AI) and @Ben look", mentions=("ben",)))
    assert [p.id for p in both.parts] == ["ai-ben"] and both.people == ("ben",)


def test_a_call_to_whichever_ai_is_answered_by_one_and_talk_about_ai_is_not_a_call():
    here = Conversation((ANN, BEN, BENS, COOK), "always")
    assert answered(here, ConversationMessage("ann", "AI, plan dinner"), Judge(which_one_fits="ai-cook")) == {"ai-cook": "called"}
    quiet = Conversation((ANN, BEN, COOK), called=("AI", "House AI"))
    assert answered(quiet, ConversationMessage("ann", "Hey House AI please plan dinner")) == {"ai-cook": "called"}
    for text in ("AI is changing work", "AI's focus is odd", "I like AI", "Cook is in already"):
        assert answered(quiet, ConversationMessage("ann", text)) == {}


def test_a_stand_in_answers_a_call_where_no_ai_takes_part():
    here = Conversation((ANN, BEN), stand_in=Participant("", "Helper", "AI"))
    assert [p.because for p in whom_it_is_for(here, ConversationMessage("ann", "AI, plan dinner")).parts] == ["called"]
    assert whom_it_is_for(here, ConversationMessage("ann", "Dinner?")).parts == () and speaker_names(here)[""] == "Helper (AI)"


def test_a_request_that_names_nobody_is_taken_up_by_one_only_where_ais_may_speak():
    judge = Judge(is_it_a_request=True, which_one_fits="ai-cook")
    here = Conversation((ANN, BEN, BENS, COOK), "when-relevant", takes_up_requests=True)
    assert answered(here, ConversationMessage("ann", "Please plan dinner"), judge) == {"ai-cook": "requested"} and judge.asked[0][0] == IS_IT_A_REQUEST
    judge = Judge(is_it_a_request=True)
    assert answered(Conversation((ANN, BEN, COOK), takes_up_requests=True), ConversationMessage("ann", "Please plan dinner"), judge) == {} and judge.asked == []


def test_two_ais_never_set_each_other_off():
    here = Conversation((ANN, ANNS, COOK), "always")
    assert answered(here, ConversationMessage("ai-ann", "AI, plan dinner", from_ai=True)) == {}
    assert answered(here, ConversationMessage("ai-ann", "@Cook (AI) plan", from_ai=True, mentions=("ai-cook", "ai-ann"))) == {"ai-cook": "addressed"}


def test_a_failing_judge_keeps_the_ais_quiet_among_people():
    def broken(question):
        raise RuntimeError("no model")
    assert answered(Conversation((ANN, BEN, COOK), "when-relevant"), ConversationMessage("ann", "Rice?"), broken) == {}
    assert answered(Conversation((ANN, ANNS, COOK)), ConversationMessage("ann", "Rice?"), broken) == {"ai-ann": "alone"}


def test_one_with_no_area_is_never_judged_relevant():
    judge = Judge(which_are_relevant=["plain", "ai-cook"])
    assert answered(Conversation((ANN, BEN, Participant("plain", "Plain", "AI"), COOK), "when-relevant"), ConversationMessage("ann", "Rice?"), judge) == {"ai-cook": "relevant"}
    assert judge.asked == [(WHICH_ARE_RELEVANT, ("ai-cook",))]


def part(here, message, judge=None):
    return whom_it_is_for(here, message, judge).parts[0]


def test_what_an_answer_may_rest_on_follows_who_reads_it():
    own = part(Conversation((ANN, ANNS)), ConversationMessage("ann", "hi"))
    assert (own.shared, own.records_of, own.readers, own.delegate, own.intent_owner) == (False, "ann", ("ann",), True, "ann")
    others_ai = part(Conversation((ANN, BENS)), ConversationMessage("ann", "hi"))
    assert (others_ai.shared, others_ai.records_of, others_ai.readers, others_ai.delegate) == (True, "", ("ann", "ben"), False)
    room = part(Conversation((ANN, BEN, ANNS)), ConversationMessage("ann", "x", mentions=("ai-ann",)))
    assert (room.shared, room.records_of, room.readers) == (True, "", ("ann", "ben"))
    public = Conversation((ANN, ANNS), open_to_others=True)
    assert whom_it_is_for(public, ConversationMessage("ann", "hi")).parts == ()      # others may be there, so she is not alone with it
    assert part(public, ConversationMessage("ann", "x", mentions=("ai-ann",))).shared is True
    character = part(Conversation((ANN, COOK)), ConversationMessage("ann", "hi"))
    assert (character.shared, character.acts_for, character.delegate) == (False, "ann", True)


def test_the_intent_owner_can_be_someone_else_than_who_writes():
    here = Conversation((ANN, BEN, ANNS, BENS), intent_owner="ben")
    got = whom_it_is_for(here, ConversationMessage("ann", "x", mentions=("ai-ann", "ai-ben"))).parts
    assert [(p.id, p.asker, p.intent_owner, p.delegate) for p in got] == [("ai-ann", "ann", "ben", False), ("ai-ben", "ann", "ben", True)]


def test_one_that_speaks_unasked_rests_on_the_conversation_alone_and_can_be_capped():
    here = Conversation((ANN, BEN, BENS, COOK), "always")
    got = whom_it_is_for(here, ConversationMessage("ann", "x", mentions=("ai-ben",)))
    assert got.unasked == ("ai-cook",) and [p.conversation_only for p in got.parts] == [False, True]
    assert [p.id for p in got.with_unasked(0).parts] == ["ai-ben"] and got.with_unasked(1) == got


def test_no_two_speakers_are_called_the_same():
    twin = Participant("ai-ben-2", "Nova", "AI", acts_for="ben")
    here = Conversation((ANN, BEN, Participant("ann-2", "Ann"), ANNS, Participant("ai-ann-2", "Nova (AI)", "AI", acts_for="ann"), twin))
    names = speaker_names(here, reader="ai-ann")
    assert names == {"ann": "Ann", "ben": "Ben", "ann-2": "Ann 2", "ai-ann": "Ann (AI) (you)", "ai-ann-2": "Nova (AI, acts for Ann)", "ai-ben-2": "Nova (AI, acts for Ben)"}
    assert (speaker_label("Zoe (AI)", True), speaker_label("", True), speaker_label("Zoe"), speaker_label("")) == ("Zoe (AI)", "AI", "Zoe", "Member")


def test_a_judge_that_is_awaited_runs_the_same_rule():
    async def judge(question):
        return ["ai-cook"]
    here, message = Conversation((ANN, BEN, BENS, COOK), "when-relevant"), ConversationMessage("ann", "Rice?")
    assert asyncio.run(whom_it_is_for_awaited(here, message, judge)) == whom_it_is_for(here, message, lambda question: ["ai-cook"])


def test_the_entry_takes_and_gives_plain_data():
    got = OneRuleForEveryChat().give({"participants": [{"id": "ann", "name": "Ann", "area": None}, {"id": "n", "name": "Nova", "kind": "AI", "team": "x"}]}, {"sender": "ann", "text": "hi"})
    assert got["parts"][0]["id"] == "n" and got["parts"][0]["because"] == "alone" and got["names"] == {"ann": "Ann", "n": "Nova (AI)"} and got["unasked"] == got["people"] == []


def test_an_ai_with_a_name_of_its_own_is_called_by_it_and_a_persons_bare_name_is_the_persons():
    here = Conversation((ANN, BEN, BENS, COOK))
    for text in ("Cook, what goes with rice?", "Hey Cook what goes with rice?", "cook: rice?"):
        assert answered(here, ConversationMessage("ann", text)) == {"ai-cook": "called"}
    for text in ("Cook the rice tonight", "Cook is making dinner", "I asked Cook, and it agreed", "Ben, can you shop?"):
        assert answered(here, ConversationMessage("ann", text)) == {}


@pytest.mark.parametrize("follows, expected", [(["ai-cook"], {"ai-cook": "followed-up"}), ([], {}), (None, {})])
def test_words_to_nobody_reach_the_ai_still_answering_their_writer_only_when_they_bear_on_it(follows, expected):
    here = Conversation((ANN, BEN, ANNS, COOK))
    judge = Judge(does_it_follow_up=follows)
    assert answered(here, ConversationMessage("ann", "only 3", answering=("ai-cook",)), judge) == expected
    assert judge.asked == [("does-it-follow-up", ("ai-cook",))]


def test_no_follow_up_is_judged_when_nothing_is_being_written_or_somebody_is_named():
    here = Conversation((ANN, BEN, COOK))
    judge = Judge(does_it_follow_up=["ai-cook"])
    assert answered(here, ConversationMessage("ann", "only 3"), judge) == {}
    assert answered(here, ConversationMessage("ann", "@Ben only 3", mentions=("ben",), answering=("ai-cook",)), judge) == {}
    assert judge.asked == []


@pytest.mark.parametrize("text", ["Ben, only 3", "hey Ben only 3"])
def test_words_that_open_with_a_persons_name_are_theirs(text):
    judge = Judge(does_it_follow_up=["ai-cook"])
    assert answered(Conversation((ANN, BEN, COOK)), ConversationMessage("ann", text, answering=("ai-cook",)), judge) == {} and judge.asked == []


def earlier(*said, minutes=1):
    return [EarlierMessage(id=str(i), sender=who, from_ai=who.startswith("ai-"), replied_to_id=to, minutes_ago=minutes) for i, (who, to) in enumerate(said)]


@pytest.mark.parametrize("thread, minutes, expected", [
    ((("ann", ""), ("ai-cook", "0")), 1, ("ai-cook",)),
    ((("ann", ""), ("ai-cook", "0"), ("ai-anns", "0")), 1, ("ai-cook", "ai-anns")),          # both that answered are asked about
    ((("ann", ""), ("ai-cook", "0"), ("ann", "")), 1, ("ai-cook",)),
    ((("ann", ""), ("ai-cook", "0"), ("ben", "")), 1, ()),                                     # somebody else has spoken
    ((("ben", ""), ("ai-cook", "0")), 1, ()),                                                 # the answer was Ben's
    ((("ann", ""), ("ai-cook", "0")), 25 * 60, ()),
])
def test_who_just_answered(thread, minutes, expected):
    assert just_answered(earlier(*thread, minutes=minutes), "ann") == expected


@pytest.mark.parametrize("reply, expected", [('{"1": "ai"}', {"ai-cook": "followed-up"}), ('{"1": "people"}', {}), ("no idea", {})])
def test_the_follow_up_judge_is_told_who_is_here(reply, expected):
    here, prompts = Conversation((ANN, BEN, COOK)), []
    judge = follow_up_judge(lambda prompt: prompts.append(prompt) or reply, here, earlier(("ann", ""), ("ai-cook", "0")))
    assert answered(here, ConversationMessage("ann", "only 3", answering=("ai-cook",)), judge) == expected
    assert "Ben" in prompts[0] and "has_just_answered_them" in prompts[0] and "only 3" in prompts[0]


def test_what_was_said_long_ago_is_still_read_and_an_ais_older_reply_is_shortened():
    from hubofhubs.api import EARLIER_MESSAGES_READ, earlier_as_read
    offer, plan = ("I'll bring the blanket", False), ("Pack the soup and the bread. " * 40, True)
    read = earlier_as_read([offer, plan, *[("noted", False)] * 20, plan])
    assert read[0] == (offer[0], False) and read[-1] == (plan[0], True)
    assert read[1][0].endswith(" [...]") and len(read[1][0]) < 310 and not read[1][1]
    assert len(earlier_as_read([offer] * 100)) == EARLIER_MESSAGES_READ


RILEY, SAM = Participant("riley", "Riley Stone"), Participant("sam", "Sam Hill")
RILEYS, SAMS = Participant("ai-riley", "Riley Stone (AI)", "AI", acts_for="riley"), Participant("ai-sam", "Sam Hill (AI)", "AI", acts_for="sam")
NOVA = Participant("ai-nova", "Nova (AI)", "AI")
TWO_AND_THEIRS = Conversation((ANN, RILEY, SAM, RILEYS, SAMS, NOVA))


@pytest.mark.parametrize("text, expected", [
    ("Riley's AI, who brings it?", {"ai-riley": "called"}), ("Riley\u2019s AI who brings it?", {"ai-riley": "called"}), ("Hi Riley Stone's AI, who brings it?", {"ai-riley": "called"}),
    ("Riley's AI and Sam's AI, who brings it?", {"ai-riley": "called", "ai-sam": "called"}), ("Nova and Sam's AI, who brings it?", {"ai-nova": "called", "ai-sam": "called"}),
    ("Hey Nova, Riley's AI and Sam's AI: who brings it?", {"ai-nova": "called", "ai-riley": "called", "ai-sam": "called"}),
    ("@Sam Hill (AI) and @Riley Stone (AI) who brings it?", {"ai-sam": "addressed", "ai-riley": "addressed"}), ("What now, @riley (ai)?", {"ai-riley": "addressed"}),
    ("Sam, ask @Riley's AI", {"ai-riley": "addressed"}), ("@Nova who brings it?", {"ai-nova": "addressed"}), ("@Sam Hill (AI) and Riley's AI, who?", {"ai-sam": "addressed", "ai-riley": "addressed"}),
    ("Riley's AI and Sam's AI are both slow", {}), ("I asked Riley's AI", {}), ("Riley, who brings it?", {}), ("@Riley Stone who brings it?", {}), ("@Riley who?", {}),
    ("write to me@riley.example (AI)", {}), ("The AI of Sam knows", {}), ("Nova and I went out", {}), ("Riley's AI is slow", {})])
def test_an_ai_named_in_words_alone_is_asked_as_one_named_by_its_id(text, expected):
    assert answered(TWO_AND_THEIRS, ConversationMessage("ann", text)) == expected


def test_a_first_name_two_share_is_settled_by_judgement_and_a_full_name_needs_none():
    here = Conversation((ANN, RILEY, Participant("riley-2", "Riley Fox"), replace(RILEYS, area="camping"), Participant("ai-riley-2", "Riley Fox (AI)", "AI", acts_for="riley-2", area="music")))
    assert answered(here, ConversationMessage("ann", "Riley's AI, which song?"), Judge(which_one_fits="ai-riley-2")) == {"ai-riley-2": "called"}
    assert answered(here, ConversationMessage("ann", "Riley Stone's AI, which song?")) == {"ai-riley": "called"}


def test_a_person_mentioned_in_words_alone_is_named_and_an_ais_words_need_the_id():
    assert whom_it_is_for(TWO_AND_THEIRS, ConversationMessage("ann", "@Riley Stone and @sam look")).people == ("riley", "sam")
    assert answered(TWO_AND_THEIRS, ConversationMessage("ai-nova", "@Sam Hill (AI) look", from_ai=True)) == {}


def test_someone_alone_who_calls_two_ais_is_answered_by_both():
    assert answered(Conversation((ANN, NOVA, RILEYS)), ConversationMessage("ann", "Nova and Riley's AI, one idea each")) == {"ai-nova": "called", "ai-riley": "called"}


CALLS = [   # how people really call an AI, and the AIs that answer without any judgement
    ("riley's ai, who brings it?", ["ai-riley"]), ("hey riley's ai what if it rains?", ["ai-riley"]), ("Rileys AI, help", ["ai-riley"]), ("RILEY'S AI: help", ["ai-riley"]), ("@riley stone (ai) help", ["ai-riley"]),
    ("hi riley's ai and sam's ai, one idea each", ["ai-riley", "ai-sam"]), ("Sam's AI & Riley's AI, help", ["ai-riley", "ai-sam"]), ("thanks Nova, and what about lunch?", ["ai-nova"]), ("nova: lunch?", ["ai-nova"]),
    ("Sam's AI could you check the time?", ["ai-sam"]), ("help us @Nova (AI)", ["ai-nova"])]
TALK = ["Riley's AI said 3 games", "riley's ai is slow", "I asked Riley's AI yesterday", "AI is changing work", "the ai in my car is odd", "Nova told me to rest", "can Riley's AI tell us?", "both AIs, what do you think?",
        "what would Nova pick?", "ai que dolor", "Riley Stone ai que bom"]


@pytest.mark.parametrize("text, expected", CALLS)
def test_a_call_needs_no_judgement(text, expected):
    judge = Judge()
    assert sorted(answered(TWO_AND_THEIRS, ConversationMessage("ann", text), judge)) == expected and not judge.asked


@pytest.mark.parametrize("text", TALK)
def test_words_that_only_name_an_ai_wake_none_without_a_judgement(text):
    assert answered(TWO_AND_THEIRS, ConversationMessage("ann", text)) == {}


@pytest.mark.parametrize("text, asked", [("can riley's ai tell us?", ("ai-riley",)), ("what would Nova pick?", ("ai-nova",)), ("Both AIs, what do you think?", ("ai-riley", "ai-sam", "ai-nova")), ("lunch at noon?", None),
                                         ("hey ai, plan lunch", None), ("Sam, can Riley's AI tell us?", None), ("ai que dolor", None)])
def test_an_ai_named_in_passing_is_asked_about(text, asked):
    judge = Judge(does_it_follow_up=list(asked or ()))
    assert answered(TWO_AND_THEIRS, ConversationMessage("ann", text, answering=()), judge) == ({one: "called" for one in asked} if asked else {"ai-riley": "called"} if "hey" in text else {})
    assert [who for kind, who in judge.asked if kind == "does-it-follow-up"] == ([asked] if asked else [])


@pytest.mark.parametrize("text", ["Sam can you pick up the chocolate on your way?", "sam did you book it?", "Sam please bring ice", "Riley Stone what time is it there?", "hey Sam can you drive?", "Will, are you coming?", "Sam bring some extra cups too if you have any",
                                  "Sam I'll be late", "Sam thanks", "Riley the cups are yours", "sam let's meet at 11", "Sam don't you have a blanket?", "Sam"])
def test_a_person_spoken_to_by_name_is_never_answered_for_by_the_ai_of_that_name(text):
    here, judge = Conversation((*TWO_AND_THEIRS.participants, Participant("will", "Will"))), Judge(does_it_follow_up=["ai-sam", "ai-riley"])
    assert answered(here, ConversationMessage("ann", text, answering=("ai-riley", "ai-sam")), judge) == {} and not judge.asked


def test_a_name_that_is_also_a_word_takes_judgement():
    here, judge = Conversation((*TWO_AND_THEIRS.participants, Participant("will", "Will"))), Judge(does_it_follow_up=["ai-sam"])
    assert answered(here, ConversationMessage("ann", "Will you make it shorter?", answering=("ai-sam",)), judge) == {"ai-sam": "followed-up"}


@pytest.mark.parametrize("text", ["Sam can't eat nuts", "Sam is vegan, swap the cheese", "Sam and I want tea", "Sam likes tea better", "Riley said three is enough", "Sam's blanket is small, what now?", "Will it fit in one bag?"])
def test_words_about_a_person_may_be_for_the_ai_still_answering(text):
    here, judge = Conversation((*TWO_AND_THEIRS.participants, Participant("will", "Will"))), Judge(does_it_follow_up=["ai-sam"])
    assert answered(here, ConversationMessage("ann", text, answering=("ai-sam",)), judge) == {"ai-sam": "followed-up"}
