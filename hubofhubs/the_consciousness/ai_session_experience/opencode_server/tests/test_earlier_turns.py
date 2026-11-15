"""A resumed conversation's earlier turns are drawn in the transcript as the person's messages and the AI's replies, oldest first."""
from hubofhubs.the_consciousness.ai_session_experience.opencode_server.bridge import Bridge


def test_earlier_turns_are_drawn_in_order():
    bridge = Bridge(lambda folder: None, "work")
    bridge.earlier([("first question", "first answer"), ("second question", "second answer")])
    rows = bridge.store.messages[bridge.root]
    kinds = [row["type"] for row in rows]
    assert kinds == ["user", "assistant", "user", "assistant"]
    assert rows[0]["text"] == "first question" and rows[3]["content"][0]["text"] == "second answer"
