"""A finding is kept however the model writes its reply down: an id in the brackets it was shown in, and a slip in how sure it is."""
import json

from hubofhubs.intelligence.subconscious.context_retriever.assemblers.digest_by_need import DigestByNeed, SourceGroup, Unit


class Replies:
    def __init__(self, reply):
        self.reply = reply

    def answer(self, messages, *, model=None, system=None, **_):
        return json.dumps(self.reply)


def found(ids, sureness):
    reply = {"findings": [{"text": "Lives on 900 a month", "source_ids": ids, "quote": ""}], "reason": "", "sureness": sureness}
    units = [Unit(str(n), "", f"record {n} " + "of many words " * 30) for n in range(1, 13)]
    return DigestByNeed(Replies(reply), "fast").digest("Can they pay 750?", [SourceGroup("told", "what they wrote", units)]).groups[0]


def test_an_id_in_the_brackets_it_was_shown_in_is_that_record_and_an_invented_one_is_dropped():
    group = found(["[1]", "99"], {"findings": "Decided", "reason": "Decided"})
    assert [finding["source_ids"] for finding in group.findings] == [["1"]]


def test_a_slip_in_how_sure_it_is_costs_no_finding():
    group = found(["2"], {"findings": "quite sure"})
    assert group.status == "analysed" and group.findings[0]["source_ids"] == ["2"]
