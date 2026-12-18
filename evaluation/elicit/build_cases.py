"""Build the case set of Elicit: written cases that say, for an interface, what the person already gave and what a scripted model reply returns, what ``elicit`` must hand back.

Run:  python3 evaluation/elicit/build_cases.py

Two groups. ``kept`` cases are behaviour Elicit had before the change of 2026-12-17 (stated values taken, a default is not missing, the question trimmed to the missing clause, an input the
caller marks as not the person's is not asked, an inferred value is a draft, an unreadable reply asks for everything); they must pass before and after. ``new`` cases are the three additions: a
``sufficient(item, value)`` check the caller passes in (a known, stated or drafted value that is too thin is still asked, a default is never checked, a check that raises keeps the value and
says so), who supplies an item comes from the item's own prompt (an item with a prompt is asked when missing, one without is not; an interface with no prompt at all keeps the caller's
``user_can_supply`` flag, default asked), and one pass over several interfaces (one model call, all missing items together, drafts first and then the least certain). No model is called:
the reply of the model is written into the case. The case passes when every key of ``expect`` equals what the case's run reports (``score.py`` says how each key is read)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

TRIP = {"solution_id": "plan-a-trip", "application_question": "Where do you want to go, and how many days can you stay?",
        "parameters": [{"name": "days", "what": "how many days", "default": "7"}],
        "inputs": [{"name": "place", "what": "the place to visit", "user_can_supply": True},
                   {"name": "saved_trips", "what": "kept earlier trips", "user_can_supply": False},
                   {"name": "budget", "what": "money to spend", "user_can_supply": True, "optional": True}]}
OWN = {"solution_id": "own-intent", "application_question": "What do you want to achieve, where are you now, and how do you like to work?", "parameters": [],
       "inputs": [{"name": "vision", "what": "the end state wanted", "prompt": "What do you want to achieve?"},
                  {"name": "current_state", "what": "where they are now", "prompt": "Where are you now?"},
                  {"name": "preferences", "what": "how they like to work", "prompt": "How do you like to work?"},
                  {"name": "kept_quests", "what": "the person's earlier quests the system keeps"}]}
MAP = {"solution_id": "ability-map", "application_question": "Which ability do you want to develop?", "parameters": [{"name": "depth", "what": "how deep", "default": "3"}],
       "inputs": [{"name": "ability", "what": "the ability to develop", "prompt": "Which ability do you want to develop?"}]}
LEFT = {"solution_id": "left", "application_question": "What is your goal?", "parameters": [], "inputs": [{"name": "goal", "what": "the goal", "prompt": "What is your goal on the left?"}]}
RIGHT = {"solution_id": "right", "application_question": "What is your goal?", "parameters": [], "inputs": [{"name": "goal", "what": "the goal", "prompt": "What is your goal on the right?"}]}
LONG_STATE = "I walk twice a week, my left knee hurts on stairs, and I have tried a gym and two apps and stopped after a month each."


def said(**values):
    return {"values": {name: {"value": value, "how": how} for name, (value, how) in values.items()}}


def case(id, group, args, expect):
    return {"id": id, "group": group, "args": args, "expect": expect}


def cases():
    one = lambda request, interface, reply, known=None, thin=None, scores=None, raises=(): {"mode": "one", "request": request, "interface": interface, "reply": reply, "known": known or {},
                                                                                             "thin": thin, "scores": scores or {}, "raises": list(raises)}
    many = lambda request, interfaces, reply, known=None, thin=None, scores=None: {"mode": "many", "request": request, "interfaces": interfaces, "reply": reply, "known": known or {},
                                                                                    "thin": thin, "scores": scores or {}, "raises": []}
    out = [
        case("kept-stated-values-are-taken", "kept", one("I want to go to Lisbon for 5 days", TRIP, said(place=("Lisbon", "stated"), days=("5", "stated"))),
             {"missing": [], "question": "", "drafts": [], "sources": {"place": "stated", "days": "stated"}, "calls": 1}),
        case("kept-a-default-is-not-missing-and-the-question-is-trimmed", "kept", one("plan a trip", TRIP, {"values": {}, "asked_by": {"place": 1, "days": 2}}),
             {"missing": ["place"], "question": "Where do you want to go?", "sources": {"days": "default"}, "calls": 1}),
        case("kept-an-input-the-caller-marks-not-the-persons-is-never-asked", "kept", one("go to Lisbon", TRIP, said(place=("Lisbon", "stated"))),
             {"missing": [], "sources": {"place": "stated", "days": "default"}, "calls": 1}),
        case("kept-known-values-skip-the-call", "kept", one("anything", TRIP, {}, known={"place": "Oslo", "days": "3", "budget": "low"}),
             {"missing": [], "calls": 0, "sources": {"place": "known", "days": "known", "budget": "known"}}),
        case("kept-an-inferred-or-unsupported-value-is-a-draft", "kept", one("somewhere warm for a week", TRIP, said(place=("Lisbon", "inferred"), days=("seven", "stated"))),
             {"missing": [], "drafts": ["days", "place"], "sources": {"place": "inferred", "days": "inferred"}}),
        case("kept-an-unreadable-reply-asks-for-everything", "kept", one("go somewhere", TRIP, "not json at all"),
             {"missing": ["place"], "question": TRIP["application_question"], "sources": {"days": "default"}, "drafts": []}),
        case("kept-no-application-question-is-a-finding", "kept", one("hello", {"solution_id": "s", "parameters": [], "inputs": [{"name": "thing", "what": "a thing"}], "application_question": ""}, {"values": {}}),
             {"missing": ["thing"], "question": "", "finding_kinds": ["no_application_question"]}),
        case("new-a-known-value-that-is-too-thin-is-still-asked", "new", one("x", OWN, {}, known={"vision": "get fit", "current_state": LONG_STATE, "preferences": "short sessions, mornings, no gym"}, thin=["get fit"]),
             {"missing": ["vision"], "thin": ["vision"], "question": "What do you want to achieve?", "calls": 0, "sources": {"vision": "known"}}),
        case("new-a-known-value-that-is-enough-is-not-asked", "new", one("x", OWN, {}, known={"vision": "run a marathon in under four hours by October", "current_state": LONG_STATE, "preferences": "short sessions"}, thin=["get fit"]),
             {"missing": [], "thin": [], "question": "", "calls": 0}),
        case("new-a-stated-value-that-is-too-thin-is-asked-again", "new", one("I want to get fit", OWN, said(vision=("get fit", "stated")), known={"current_state": LONG_STATE, "preferences": "short sessions"}, thin=["get fit"]),
             {"missing": ["vision"], "thin": ["vision"], "drafts": [], "sources": {"vision": "stated"}, "question": "What do you want to achieve?"}),
        case("new-a-drafted-value-that-is-too-thin-is-a-draft-and-asked", "new", one("something about my health", OWN, said(vision=("improve my health", "inferred")), known={"current_state": LONG_STATE, "preferences": "short sessions"}, thin=["improve my health"]),
             {"missing": ["vision"], "thin": ["vision"], "drafts": ["vision"], "sources": {"vision": "inferred"}}),
        case("new-a-default-is-never-checked", "new", one("develop telepathy", MAP, said(ability=("telepathy", "stated")), thin=["3"]),
             {"missing": [], "thin": [], "sources": {"depth": "default", "ability": "stated"}}),
        case("new-a-check-that-raises-keeps-the-value-and-says-so", "new", one("x", OWN, {}, known={"vision": "run a marathon by October", "current_state": LONG_STATE, "preferences": "short sessions"}, raises=["vision"]),
             {"missing": [], "thin": [], "finding_kinds": ["sufficiency_check_failed"], "sources": {"vision": "known"}}),
        case("new-an-item-with-a-prompt-is-asked-in-its-own-words", "new", one("I want to run a marathon", OWN, said(vision=("run a marathon", "stated"))),
             {"missing": ["current_state", "preferences"], "question": "Where are you now? How do you like to work?", "calls": 1}),
        case("new-an-item-without-a-prompt-is-not-asked-when-others-have-one", "new", one("hello", OWN, {"values": {}}),
             {"missing": ["vision", "current_state", "preferences"], "question": "What do you want to achieve? Where are you now? How do you like to work?"}),
        case("kept-without-any-prompt-the-callers-flag-decides-and-an-unflagged-item-is-asked", "kept",
             one("plan a trip", {"solution_id": "t", "application_question": "Where to?", "parameters": [], "inputs": [{"name": "place", "what": "the place"}, {"name": "kept", "what": "kept trips", "user_can_supply": False}]}, {"values": {}}),
             {"missing": ["place"], "question": "Where to?"}),
        case("new-interface-of-reads-an-items-own-prompt-and-guesses-nothing-from-its-words", "new",
             {"mode": "interface_of", "row": {"solution_id": "s", "parameters": "None.", "inputs": "The request; where the consumer's records are kept; the place to visit \"Where do you want to go?\"; optionally one person.", "application_question": "Where to?"}},
             {"inputs": [["request", False, ""], ["where_consumer_records_are", True, ""], ["place_visit", True, "Where do you want to go?"], ["optionally_one_person", True, ""]]}),
        case("new-several-interfaces-are-elicited-in-one-call-and-asked-together-drafts-first", "new",
             many("I want to develop telepathy and get fit", [OWN, MAP], {"values": {"ability-map.ability": {"value": "telepathy", "how": "stated"}, "own-intent.preferences": {"value": "short sessions", "how": "inferred"}}},
                  known={"own-intent": {"vision": "get fit"}}, thin=["get fit"], scores={"get fit": 0.3}),
             {"calls": 1, "order": ["own-intent.preferences", "own-intent.current_state", "own-intent.vision"], "reasons": ["draft", "missing", "thin"]}),
        case("new-several-interfaces-with-everything-known-and-enough-make-no-call", "new",
             many("anything", [OWN, MAP], {}, known={"own-intent": {"vision": "run a marathon by October", "current_state": LONG_STATE, "preferences": "short sessions"}, "ability-map": {"ability": "telepathy"}}, thin=["get fit"]),
             {"calls": 0, "order": [], "reasons": []}),
        case("new-the-same-item-name-in-two-interfaces-is-kept-apart", "new",
             many("I want to learn Spanish and run a marathon", [LEFT, RIGHT], {"values": {"left.goal": {"value": "learn Spanish", "how": "stated"}, "right.goal": {"value": "run a marathon", "how": "stated"}}}),
             {"calls": 1, "order": [], "values_by": {"left": {"goal": "learn Spanish"}, "right": {"goal": "run a marathon"}}}),
        case("new-an-unreadable-reply-over-several-interfaces-asks-for-everything", "new",
             many("go somewhere", [OWN, TRIP], "not json at all"),
             {"calls": 1, "order": ["own-intent.vision", "own-intent.current_state", "own-intent.preferences", "plan-a-trip"], "reasons": ["missing", "missing", "missing", "missing"]}),
    ]
    return out


def main() -> None:
    built = cases()
    (HERE / "cases.json").write_text(json.dumps(built, indent=1) + "\n")
    print(len(built), "cases:", sum(c["group"] == "kept" for c in built), "kept,", sum(c["group"] == "new" for c in built), "new")


if __name__ == "__main__":
    main()
