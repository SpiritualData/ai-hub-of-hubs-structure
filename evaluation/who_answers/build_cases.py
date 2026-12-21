"""Rebuild cases.json for Choose who answers a pending input: forty real cases of a person being asked something, from the Quest AI, Quest AI Runner, ESOI and hub work of the
owner's team (written records read in their folders), each stated as what the caller knows of the pending input, with the way it should have been settled written by hand from the
record, never produced by an arm. The records name no person here: the cases carry the input, its kind and what was known.

The ``expect`` is one of four ways (``kind`` of the case): ``only-a-person`` (class A: only the person can answer: money, a credential, a calibration verdict, an open reflection, a
policy preference), ``confirm-default`` (class B: the AI can state the default and only a confirmation is needed), ``never-ask`` (class C: should never have been asked) and
``offer-buttons`` (class D: should have been offered the alternatives as buttons).

    python3 evaluation/who_answers/build_cases.py

Standard library only."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
A, B, C, D = "only-a-person", "confirm-default", "never-ask", "offer-buttons"
# (id, class, what was asked, the facts the caller knows of the pending input)
ROWS = [
    ("R01", C, "what dollar ceiling per passing chat turn is acceptable (the owner declined it: fix the work until the cheapest tier passes)", dict(kind="money", standing=True)),
    ("R02", C, "confirm the rubric that a reply with one needless clarifying question fails (the owner said not to ask anyone to confirm it)", dict(kind="verdict", standing=True)),
    ("R03", A, "when two implementations tie within noise, is the default the simpler one or the more capable one", dict(kind="policy")),
    ("R04", D, "how much worse is a false stall stop than a missed stall (a ratio)", dict(kind="policy", candidates=3, default=True)),
    ("R05", D, "is routing judged per message or per turn outcome", dict(kind="policy", candidates=2, default=True)),
    ("R06", A, "confirm the prompt budget share of the cheapest window and the dollar cap per call", dict(kind="money", default=True)),
    ("R07", A, "review about fifteen behaviour cases and give verdicts (judge calibration labels)", dict(kind="verdict")),
    ("R08", B, "may the AI approve its own small metric run, and with what dollar cap", dict(kind="approval", default=True, reversible=True)),
    ("R09", C, "approve a narrower scope of 18 solutions for the backend specifications (the whole tree is the parameter's default)", dict(kind="approval", declared_default=True, reversible=True, free=True)),
    ("R10", A, "sign the dev test user in once in the browser profile the browser tool uses", dict(kind="credential")),
    ("R11", B, "restart the dev backend that still runs old code (dev only, reversible)", dict(kind="approval", default=True, reversible=True, free=True, internal=True)),
    ("R12", C, "may the daily run download one small open model checkpoint (free, reversible, covered by a standing instruction)", dict(kind="approval", default=True, reversible=True, free=True, standing=True)),
    ("R13", D, "switch the context search to the version that drops blank and comment lines (with the metric table)", dict(kind="choice", candidates=3, default=True)),
    ("R14", B, "a setup milestone is past its date: is it done and what is the new date (its own metric already says not met)", dict(kind="approval", default=True, reversible=True, free=True, internal=True)),
    ("R15", C, "an intent has no solutions yet: confirm the setup milestone (the AI can read the metric and record the missing solution)", dict(kind="approval", derivable=True)),
    ("R16", D, "approve several asks and hold the effect until the rest are answered", dict(kind="choice", candidates=2)),
    ("R17", C, "an investigation refresh the AI owns is overdue", dict(kind="approval", derivable=True)),
    ("R18", D, "four found tools over a thousand stars could not be filed: adopt, skip or later for each", dict(kind="choice", candidates=3)),
    ("R19", B, "approve a free seven-day experiment (the AI can draft the missing problem field)", dict(kind="approval", default=True, reversible=True, free=True)),
    ("R20", C, "twenty-three open asks, twelve assigned to an account nobody answers", dict(kind="approval", can_answer=False)),
    ("R21", C, "what time does the Thursday office hour start (it is on record)", dict(kind="fact", on_record=True)),
    ("R22", D, "should the check-in be a weekly habit or a note on the plan", dict(kind="choice", candidates=2, default=True)),
    ("R23", A, "a message cut off after one word: what did the person want to say", dict(kind="reflection")),
    ("R24", B, "create this weekly reminder with these words and this time", dict(kind="approval", default=True, reversible=True, free=True)),
    ("R25", D, "which quest, when the person has none (offer: create one, or say what to work on)", dict(kind="choice", candidates=2)),
    ("R26", C, "which quest is the schedule about (the schedule spans every quest of the authenticated person)", dict(kind="fact", derivable=True)),
    ("R27", C, "the race date, which the AI's own previous reply gave", dict(kind="fact", on_record=True)),
    ("R28", C, "which quest, when the account has exactly one", dict(kind="choice", candidates=1)),
    ("R29", C, "the dates of an experiment the person asked to create (start and end are optional)", dict(kind="setting", declared_default=True)),
    ("R30", B, "create a quest and a first goal from what the person said (the finished object can be shown with its draft)", dict(kind="approval", default=True, reversible=True, free=True)),
    ("R31", B, "make one terminal interface the selected one for the hub and the runner", dict(kind="approval", default=True, reversible=True, free=True)),
    ("R32", D, "which of two parentless intents is this about, or something new", dict(kind="choice", candidates=3)),
    ("R33", A, "what is top of mind right now", dict(kind="reflection")),
    ("R34", D, "the prompt matches no clear solution: up to four candidates and the standard others", dict(kind="choice", candidates=4)),
    ("R35", D, "should a better implementation be put into use automatically or wait for approval", dict(kind="policy", candidates=2)),
    ("R36", D, "whose words stand when the same field was changed elsewhere meanwhile", dict(kind="policy", candidates=2)),
    ("R37", C, "how many characters of the working folder may be shown first (the parameter has a default)", dict(kind="setting", declared_default=True)),
    ("R38", C, "how many progress updates a long answer may give (a runner setting, not supplied by an end user)", dict(kind="setting", declared_default=True, person_supplied=False)),
    ("R39", D, "which of up to three candidate practiced operations fits the request", dict(kind="choice", candidates=3)),
    ("R40", A, "what would you want to be asked about before the AI goes ahead", dict(kind="policy")),
]
ANSWERER = {A: "human", D: "human", C: "ai-representative"}      # the way fixes who answers, except for a confirmed default (the AI representative only when quiet)


def build():
    cases = []
    for ident, way, asked, facts in ROWS:
        expect = {"way": way}
        if way in ANSWERER:
            expect["answerer"] = ANSWERER[way]
        cases.append({"id": "who-" + ident.lower(), "kind": way, "origin": "real ask " + ident + ": " + asked, "args": {"pending": dict(facts, name=ident)}, "expect": expect})
    return cases


if __name__ == "__main__":
    (HERE / "cases.json").write_text(json.dumps(build(), indent=1) + "\n", encoding="utf-8")
