"""A reply that was still being written when more was said never went out, and the worker is told so."""

from hubofhubs.intelligence.mind.one_worker.conversation import Conversation
from hubofhubs.intelligence.mind.request_record import Asked, RequestRecord
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ModelTurn


class Reader:
    whole_life, waits, private_roots, preferences, voice, liked = False, False, (), (), "", ""


def test_the_worker_is_told_that_its_reply_was_not_sent():
    seen = []

    def turn(transcript, system, tools):
        seen.append(transcript[-1]["text"])
        return ModelTurn(text="an answer")

    conversation = Conversation(turn, Reader())
    record = RequestRecord(Asked(words="how do I bake bread"))
    conversation.decide(record, ())
    conversation.decide(record.heard([{"by": "them", "text": "without a pot"}]), ())
    assert "without a pot" in seen[-1] and brief_text("one_worker_not_sent") in seen[-1] and brief_text("one_worker_not_sent") not in seen[0]
