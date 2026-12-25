"""Route a Request, offline with a scripted model and a scripted planner: the closed list of routes, the structure of the plan-derived route, and that an unusable reply raises."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[5]))
from hubofhubs.intelligence.mind.request_router.routing import (  # noqa: E402
    MajorityFloor, PlanDerived, RouteError, SingleClassifier, parse_route, route_from_report)


class Plumbing:
    def __init__(self, reply):
        self.reply, self.asked = reply, []

    def ask(self, prompt, tier=""):
        self.asked.append((prompt, tier))
        return self.reply


class Planner:
    def __init__(self, pieces):
        self.pieces = pieces

    def plan(self, request, context=None, target=None, guidance=None, unmet=None):
        return self.pieces


def test_the_classifier_asks_once_with_the_view_and_returns_the_route():
    plumbing = Plumbing('{"route": "act", "reason": "asks to move a milestone"}')
    answer = SingleClassifier(plumbing).route("podcast listeners", {"view": "Milestones: podcast listeners"})
    assert answer == {"route": "act", "reason": "asks to move a milestone"}
    assert len(plumbing.asked) == 1 and "Milestones: podcast listeners" in plumbing.asked[0][0] and "em dashes" in plumbing.asked[0][0]


@pytest.mark.parametrize("reply", ["not json", "[]", '{"route": "deep"}', '{"reason": "x"}', ""])
def test_a_reply_that_is_not_a_route_from_the_list_raises_and_is_never_guessed_at(reply):
    with pytest.raises(RouteError):
        parse_route(reply)


def test_a_fenced_reply_is_read():
    assert parse_route('```json\n{"route": "draft", "reason": "text"}\n```')["route"] == "draft"


@pytest.mark.parametrize("report,route", [
    ({"needs_more": True, "reply_deliverable": True, "intent": "act"}, "clarify"),
    ({"reply_deliverable": True, "intent": "act"}, "draft"),
    ({"intent": "act"}, "act"),
    ({"worker": "edit-files-as-asked", "intent": "ask"}, "act"),
    ({"worker": "search-the-web", "intent": "ask"}, "information"),
    ({}, "information"),
])
def test_the_route_of_a_plan_report_is_decided_by_structure(report, route):
    assert route_from_report(report)["route"] == route


def test_plan_derived_calls_the_planner_and_reads_only_the_worker_that_changes_something():
    assert PlanDerived(Planner([{"piece": "x", "tool": "edit-files-as-asked"}])).route("edit it")["route"] == "act"
    assert PlanDerived(Planner([{"piece": "x", "tool": "search-the-web"}])).route("what is it")["route"] == "information"
    assert PlanDerived(Planner([])).route("")["route"] == "clarify"


def test_a_consumer_planner_report_can_say_draft():
    class Mine(PlanDerived):
        def report(self, request, context=None):
            return {"reply_deliverable": True}
    assert Mine(Planner([])).route("write a caption")["route"] == "draft"


def test_the_floor_always_says_information():
    assert MajorityFloor().route("anything")["route"] == "information"


# --- the path arms: labelled requests recalled by meaning, one decision ---------------------------------------------------------------------------------------------------------------
from hubofhubs.intelligence.mind.request_router.interface import PATH_ROUTE, PATHS  # noqa: E402
from hubofhubs.intelligence.mind.request_router.routing import ExamplesClassifier, LabelledPaths, NearestVote, parse_path  # noqa: E402

WORDS = ["alpha", "beta", "gamma"]
EXAMPLES = [{"label": "quick_operation", "example": "alpha alpha one", "context": "Message: alpha alpha one"},
            {"label": "quick_operation", "example": "alpha alpha two"},
            {"label": "web_search", "example": "beta beta one"},
            {"label": "ask_first", "example": "gamma gamma one"}, {"label": "not_a_path", "example": "alpha ignored"}]


def embed(texts):
    return [[float(t.count(w)) for w in WORDS] for t in texts]


def test_every_path_implies_one_route_and_the_labelled_requests_ignore_unknown_labels():
    assert set(PATH_ROUTE) == set(PATHS) and set(PATH_ROUTE.values()) <= {"information", "act", "draft", "clarify"}
    assert len(LabelledPaths(EXAMPLES, embed).rows) == 4


def test_the_nearest_vote_makes_no_model_call_and_leaves_the_request_itself_out():
    vote = NearestVote(LabelledPaths(EXAMPLES, embed), k=3)
    assert vote.route("alpha alpha three")["path"] == "quick_operation"
    assert vote.route("alpha alpha one")["path"] == "quick_operation"
    with pytest.raises(RouteError):
        NearestVote(LabelledPaths([], embed)).route("alpha")


def test_the_examples_classifier_asks_once_with_the_nearest_labelled_requests_the_facts_and_the_table():
    plumbing = Plumbing('{"path": "web_search", "reason": "needs the web"}')
    arm = ExamplesClassifier(plumbing, LabelledPaths(EXAMPLES, embed), k=2)
    answer = arm.route("beta beta three", {"facts": "a shared team chat", "before": "an earlier line"})
    assert answer == {"path": "web_search", "route": "information", "reason": "needs the web"}
    prompt, tier = next(a for a in plumbing.asked if '"thing"' not in a[0])
    assert "Path: web_search" in prompt and "Place: a shared team chat" in prompt and "Earlier message: an earlier line" in prompt
    assert "no_action:" in prompt and "em dashes" in prompt and tier == "cheap"


@pytest.mark.parametrize("reply", ["nope", '{"path": "deep"}', '{"route": "act"}', ""])
def test_a_reply_that_names_no_path_raises(reply):
    with pytest.raises(RouteError):
        parse_path(reply)


@pytest.mark.parametrize("path, ending, expected", [
    ("quick_operation", {"thing": "the old goal", "kind": "whole", "verb": "clear out", "names": "none"}, "ask_first"),
    ("quick_operation", {"thing": "the old goal", "kind": "whole", "verb": "archive", "names": "archive"}, "quick_operation"),
    ("quick_operation", {"thing": "tomorrow afternoon", "kind": "part", "verb": "clear", "names": "none"}, "quick_operation"),
    ("quick_operation", {"thing": "", "kind": "whole", "verb": "", "names": "none"}, "quick_operation"),
    ("quick_operation", None, "quick_operation"),
    ("decline", {"thing": "the old goal", "kind": "whole", "verb": "clear out", "names": "none", "whom": "the coach"}, "decline"),
    ("decline", {"thing": "the old goal", "kind": "whole", "verb": "clear out", "names": "none", "whom": ""}, "ask_first")])
def test_an_order_that_something_goes_without_saying_how_is_asked_about(path, ending, expected):
    class Two:
        def ask(self, prompt, tier="cheap"):
            if '"thing"' in prompt or '"whom"' in prompt:
                return json.dumps(ending) if ending else "not readable"
            return json.dumps({"path": path, "reason": "r"})
    assert ExamplesClassifier(Two(), LabelledPaths(EXAMPLES, embed), k=2).route("beta beta three")["path"] == expected


@pytest.mark.parametrize("message, answer, report, expected", [
    ("still missing here", "look", "it is missing", "ask_first"),       # not a copy of what the person wrote
    ("still missing here", "look", "still missing here", "quick_operation"),
    ("get rid of it", "order", "get rid of it", "ask_first"),
    ("get rid of it", "look", "", "ask_first")])
def test_a_report_that_the_change_just_made_is_missing_is_put_right_not_asked_about(message, answer, report, expected):
    class Two:
        def ask(self, prompt, tier="cheap"):
            if '"done"' in prompt:
                return json.dumps({"done": "added 'Buy jars'", "answer": answer, "report": report})
            return json.dumps({"path": "ask_first", "reason": "r"}) if '"path"' in prompt else "not readable"
    arm = ExamplesClassifier(Two(), LabelledPaths(EXAMPLES, embed), k=2)
    assert arm.route(message, {"before": "Done, I added 'Buy jars' to your quest."})["path"] == expected
    assert arm.route(message)["path"] == "ask_first"      # no change was made before it
