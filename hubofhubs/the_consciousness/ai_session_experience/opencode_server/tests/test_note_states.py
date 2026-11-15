"""A note typed during a run is shown as it really is: queued, then handed to the AI (drawn in the transcript at that moment), then taken up. Home and End edit the text."""
from hubofhubs.the_consciousness.ai_session_experience.opencode_server import client
from hubofhubs.the_consciousness.ai_session_experience.opencode_server.bridge import Bridge
from hubofhubs.the_consciousness.ai_session_experience.session_events import Step
from hubofhubs.the_consciousness.ai_session_experience.terminal_experience import present


def typed(bridge, text):
    iid = bridge.store.enqueue_user(bridge.root, text, "steer")
    bridge.translator.correction_sent(iid, text)
    return iid


def test_a_note_is_queued_then_handed_over_then_taken_up():
    bridge = Bridge(lambda folder: None, "work")
    iid = typed(bridge, "use the other device")
    note = bridge.translator.corrections[0]
    assert note["state"] == "queued" and bridge.store.pending[bridge.root]
    bridge.sink(Step(step_id=iid, kind="message-received", label="use the other device", state="running"))
    assert note["state"] == "handed" and note["taken_up"] is False
    assert not bridge.store.pending[bridge.root]                                  # drawn in the transcript now, not left waiting at the bottom
    assert [m["type"] for m in bridge.store.messages[bridge.root]] == ["user"]
    bridge.sink(Step(step_id=iid, kind="message-received", label="use the other device", state="done"))
    assert note["state"] == "taken_up" and note["taken_up"] is True


def test_the_closing_words_tell_handed_from_taken_up():
    assert "handed to the AI" in present.step_line(Step(kind="message-received", label="x", state="running"))
    assert "taken up" in present.step_line(Step(kind="message-received", label="x", state="done"))


def test_home_and_end_edit_the_text_and_ctrl_home_and_end_move_through_the_messages():
    keys = client.settings("full")["keybinds"]
    assert "home" in keys["input.line.home"].split(",") and "end" in keys["input.line.end"].split(",")
    assert "ctrl+home" in keys["session.first"].split(",") and "ctrl+end" in keys["session.last"].split(",")
    assert "home" not in keys["session.first"].split(",") and "end" not in keys["session.last"].split(",")
