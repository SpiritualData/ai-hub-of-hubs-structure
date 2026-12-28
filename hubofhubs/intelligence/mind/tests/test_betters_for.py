"""A reply with nothing wrong in it is not written again once the person has waited long."""
import time

from hubofhubs.intelligence.mind.request_flow import Limits, write_reply
from hubofhubs.intelligence.mind.request_record import REQUEST, Asked, Finding, RequestRecord


class Parts:
    def __init__(self, finding):
        self.finding, self.written = finding, 0

    def write(self, record):
        self.written += 1
        return f"reply {self.written}"

    def check(self, record, text):
        return [self.finding] if self.written == 1 else []


def run(optional, waited):
    parts = Parts(Finding(REQUEST, "better", optional=optional))
    write_reply(RequestRecord(Asked("hello")), parts, Limits(betters_for=10.0), began=time.monotonic() - waited)
    return parts.written


def test_only_a_late_optional_finding_is_left_unwritten():
    assert run(True, 11) == 1
    assert run(True, 1) == 2
    assert run(False, 11) == 2
