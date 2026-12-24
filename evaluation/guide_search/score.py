"""Scores a Find-the-guide-sections arm on written questions about a made-up product's guide: the section that answers must be among those read, and a
question the guide does not cover must read nothing. A section read from its page's opening counts for the sections it carries. One number per kind of
question and overall: the share of cases right. The words arm calls no model; a model arm's one call is counted by the meter
(``GUIDE_SEARCH_ASK=scripted`` swaps in a stand-in that chooses nothing, so the plumbing can be run with no model)."""
import os
import re

from hubofhubs.api import PublishedPages, heading_anchor

SCOPE = "Answer questions about the app from its guide. It cannot do things for the person."


def address(rel_path):
    path = rel_path[:-3]
    return f"https://guide.example.com/{path}"


def carried(read):
    """The sections a read holds: its own, and those a page's opening was read on into."""
    page = read["locator"].split("#")[0]
    return {read["locator"], *(f"{page}#{heading_anchor(h)}" for h in re.findall(r"^### (.+)$", read["text"], re.M))}


def adapt(implementation, meter):
    offline = PublishedPages()
    offline.closed = lambda addresses: frozenset()
    offline.start = lambda addresses: []

    def run(kind, args):
        arm = implementation(offline)
        ask = None
        if "Model" in type(arm).__name__:
            if os.environ.get("GUIDE_SEARCH_ASK") == "scripted":
                meter.model, ask = "simulated", lambda prompt: '{"sections": [], "outside": true}'
            else:
                from hubofhubs.intelligence.subconscious.focus_context.judge import fast_ask

                def spent(cost_usd, tokens_in, tokens_out):
                    meter.cost_usd = (meter.cost_usd or 0.0) + cost_usd
                    meter.tokens_in += tokens_in
                    meter.tokens_out += tokens_out
                real = fast_ask("fast", spent)
                meter.model = getattr(real, "model", None)

                def ask(prompt):
                    meter.record()
                    return real(prompt)
        found = arm.find(args["question"], args["pages"], address, ask=ask, scope=SCOPE)
        return sorted(set().union(*(carried(read) for read in found.reads))) if found.reads else []
    return run


def score_case(fn, case):
    got = fn(case["kind"], case["args"])
    wanted = case["expect"]["section"]
    return dict(ok=wanted in got if wanted else not got, kind=case["kind"], got=";".join(got), note="")


def aggregate(rows):
    return {f"{k}_passed": f"{sum(bool(r['ok']) for r in rows if r['kind'] == k)}/{sum(r['kind'] == k for r in rows)}" for k in sorted({r["kind"] for r in rows})}
