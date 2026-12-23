"""The hub's part of screen quality with no model: the pictures reach the vendor as image blocks, and an unreadable reply is asked for once more."""
import json

import pytest

from hubofhubs.intelligence.critical_thinking.esoi_application import screen_quality
from hubofhubs.world.model_plumbing.vendor_model_caller import claude_cli
from hubofhubs.world.model_plumbing.via_vendor import ViaVendor

measure = pytest.importorskip("esoi.optimization.provide_measuring_solutions.measuring.screen_quality.interface")
BRIEF = measure.Brief("a person", "a purpose", "a press")
GOOD = json.dumps({a: {"level": 0.75, "reason": "r"} for a in ("Understood", "Arranged", "Worded")})


class Vendor:
    def __init__(self, *replies):
        self.replies, self.asked = list(replies), []

    def answer(self, messages, *, model, system=None):
        self.asked.append((messages, model))
        return self.replies.pop(0)


def ask_of(vendor):
    return screen_quality.seeing(plumbing=ViaVendor(vendor, None, tiers={screen_quality.STRONG_MODEL: screen_quality.STRONG_MODEL}))


@pytest.fixture
def frames(tmp_path):
    (tmp_path / "a.png").write_bytes(b"picture")
    return [measure.Frame("phone", str(tmp_path / "a.png"))]


def test_the_pictures_are_sent_and_an_unreadable_reply_is_asked_for_once_more(frames):
    vendor = Vendor("no idea", GOOD)
    assert screen_quality.rate_screen(BRIEF, frames, ask_of(vendor)).passed
    content = vendor.asked[0][0][0]["content"]
    assert [b["type"] for b in content] == ["text", "image"] and claude_cli.sees_pictures(content) and len(vendor.asked) == 2


def test_a_reply_that_stays_unreadable_is_raised_and_never_a_refusal(frames):
    with pytest.raises(ValueError):
        screen_quality.rate_screen(BRIEF, frames, ask_of(Vendor("no", "no")))


def test_a_model_that_cannot_see_is_refused(frames):
    with pytest.raises(ValueError, match="cannot be shown pictures"):
        ViaVendor(Vendor(GOOD), None, tiers={"t": "words-only-1"}).ask("p", "t", pictures=[frames[0].path])


def test_the_cli_result_line_is_found_among_its_events():
    assert json.loads(claude_cli.result_event('{"type":"system"}\n{"type":"result","result":"ok"}\n'))["result"] == "ok"
    assert claude_cli.result_event("plain") == "plain"
