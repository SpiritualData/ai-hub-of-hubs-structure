"""A reply from reads puts the rules in the system prompt and the message to answer last."""
from hubofhubs.api import reply_from_reads


class Provider:
    def answer(self, messages, model=None, system=None, **kw):
        self.seen = (messages, model, system)
        return " A quest is a goal. "


def test_the_message_is_last_and_the_rules_are_the_whole_system_prompt():
    provider = Provider()
    text = reply_from_reads(provider, message="What can you do?", reads=[{"text": "GUIDE"}, {"text": ""}], rules="RULES", model="m", conversation="earlier turn")
    messages, model, system = provider.seen
    prompt = messages[0]["content"]
    assert text == "A quest is a goal." and system == "RULES" and model == "m" and len(messages) == 1
    assert prompt.endswith("What can you do?")
    assert prompt.index("GUIDE") < prompt.index("earlier turn") < prompt.index("THE MESSAGE TO ANSWER")


def test_a_message_with_nothing_read_and_nothing_before_it_stands_alone():
    provider = Provider()
    reply_from_reads(provider, message="Thanks", reads=[], rules="RULES", model=None)
    assert provider.seen[0][0]["content"].startswith("THE MESSAGE TO ANSWER")


def test_a_step_the_list_calls_optional_may_be_left_out():
    from hubofhubs.intelligence.mind.response_writer.reply_from_reads import skipped_steps
    listed = "1. Tap **Add habit**.\n2. Set **Frequency**.\n3. Optional: switch on **Do not count**.\n4. Tap **Create Habit**."
    assert skipped_steps("1. Tap **Add habit**.\n2. Set **Frequency**.\n3. Tap **Create Habit**.", [listed]) == []
