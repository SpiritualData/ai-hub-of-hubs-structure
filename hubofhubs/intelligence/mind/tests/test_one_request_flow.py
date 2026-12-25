"""The hub's front door through the request flow: ``OneRequestFlow`` over the hub's own operations, with the real Delegation.

The model, the workers and the gate are scripted; nothing leaves the machine."""
import json

from hubofhubs.intelligence.mind.delegation.delegation import ToTools
from hubofhubs.intelligence.mind.one_request_flow import STOPPED_REPLY, OneRequestFlow
from hubofhubs.world.model_plumbing.vendor_model_caller.tool_calling import ModelTurn, ToolCall


class Vendor:
    """A scripted model with tool calls; its check passes every claim. ``turns`` are given in order, a turn that is an error is raised."""

    def __init__(self, *turns):
        self.turns, self.given, self.asked = list(turns), [], 0

    def tool_turn(self, transcript, *, model, system="", tools=None):
        self.given.append(([dict(m) for m in transcript], list(tools or ())))
        turn = self.turns.pop(0)
        if isinstance(turn, Exception):
            raise turn
        return turn

    def answer(self, messages, *, model, system=None, layers=None):
        self.asked += 1
        return json.dumps({"verdicts": [{"n": n, "fails": False, "quote": ""} for n in range(1, 41)], "failing": [], "judged": 40})

    def complete(self, prompt, *, model=None, system=None):
        return self.answer([{"role": "user", "content": prompt}], model=model)


class Tools:
    def __init__(self, **got):
        self.parts, self.got, self.used = {}, got, []

    def use(self, category, request, cancel_check=None, authority=None):
        self.used.append((category, request))
        return self.got[category.replace("-", "_")]


class Hit:
    title, url, snippet = "Download Python", "https://www.python.org/downloads/", "The current stable release."


class Search:
    hits, answer = [Hit()], "Python 3.15 is the current stable release."


class Run:
    met, output, error = True, "The tests of calc.py pass now.", ""


class Gate:
    def __init__(self, refused=""):
        self.refused, self.seen = refused, []

    def gate(self, piece, request="", person="", weights=None, handled=(), evidence=None):
        self.seen.append(piece["tool"])
        return {"refused": self.refused, "decided": {"reason": "it rewrites a file"}, "taken": []}


class Tiers:
    def choose(self):
        return {"fast": {"arm": ("anthropic", "a-fast-model")}}


class NoModelDoor:
    def think(self, request, **given):
        return {"text": "answered with no model", "results": [], "pieces": []}


def flow(vendor, tools=None, gate=None):
    tools = tools or Tools()
    mind = OneRequestFlow(vendor, Tiers(), ToTools(tools, science=None), gate or Gate(), tools, intake=None, planner=None, writer=None, replanner=None)
    mind.without_model = NoModelDoor()
    return mind, tools


def calls(name, **args):
    return ModelTurn(calls=[ToolCall(id="c-" + name, name=name, args=args)])


def says(text):
    return ModelTurn(text=text)


def test_a_plain_question_uses_no_tool():
    vendor = Vendor(says("A tree is a tall plant with a trunk."))
    mind, tools = flow(vendor)
    got = mind.think("What is a tree?")
    assert got["text"] == "A tree is a tall plant with a trunk." and tools.used == [] and len(vendor.given) == 1
    assert got["results"][0]["met"] is True and got["stopped"] == ""


def test_a_web_question_is_one_read_then_a_reply():
    reply = "Python 3.15 is the current stable release, see [Download Python](https://www.python.org/downloads/)."
    vendor = Vendor(calls("search-the-web", query="latest Python"), says(reply))
    mind, tools = flow(vendor, Tools(search_the_web=Search()))
    got = mind.think("What is the latest stable version of Python?")
    assert got["text"] == reply and tools.used == [("search-the-web", "latest Python")]
    assert got["results"][0]["items"][0]["url"] == Hit.url
    assert "search-the-web" in [step["solution"] for step in got["steps"]]


def test_work_is_handed_to_an_agent_session_when_it_is_allowed():
    name = "delegate-work-to-agent-sessions"
    vendor = Vendor(calls(name, goal="make the tests pass", brief="calc.py", their_words="make the tests pass"), says("The tests of calc.py pass now."))
    gate = Gate()
    mind, tools = flow(vendor, Tools(delegate_work_to_agent_sessions=Run()), gate)
    got = mind.think("make the tests pass", authority={"allow": [name]})
    assert tools.used == [(name, {"goal": "make the tests pass", "brief": "calc.py"})] and gate.seen == [name]
    assert got["text"] == "The tests of calc.py pass now." and got["results"][0]["met"] is True


def test_a_risky_change_waits_and_says_why():
    name = "edit-files-as-asked"
    vendor = Vendor(calls(name, goal="rewrite calc.py", brief="all of it", their_words="rewrite calc.py"), says("That waits for your yes: it rewrites a file."))
    mind, tools = flow(vendor, gate=Gate(refused="asked"))
    got = mind.think("rewrite calc.py", authority={"allow": [name]})
    assert tools.used == [] and got["results"][0]["refused"] == "asked"
    assert "it rewrites a file" in json.dumps(vendor.given[-1][0], default=str)


def test_a_change_they_have_not_allowed_is_refused_with_how_to_allow_it():
    name = "edit-files-as-asked"
    vendor = Vendor(calls(name, goal="fix calc.py", brief="add", their_words="Fix calc.py"), says("To let me change things, run `ahohs work` there."))
    mind, tools = flow(vendor)
    got = mind.think("Fix calc.py")
    assert tools.used == [] and got["results"][0]["refused"] in ("asked", "authority")
    assert "ahohs work" in json.dumps(vendor.given[-1][0], default=str)


def test_a_request_that_was_cancelled_asks_no_model():
    vendor = Vendor()
    got = flow(vendor)[0].think("What is a tree?", cancelled=lambda: True)
    assert got["text"] == STOPPED_REPLY and vendor.given == [] and got["results"][0]["refused"] == "cancelled"


def test_a_cancel_while_it_works_stops_before_the_next_model_call():
    vendor = Vendor(calls("search-the-web", query="x"))
    mind, tools = flow(vendor, Tools(search_the_web=Search()))
    got = mind.think("Search for x", cancelled=lambda: bool(tools.used))
    assert got["text"] == STOPPED_REPLY and len(vendor.given) == 1


def test_with_no_model_that_takes_tool_calls_the_other_implementation_answers():
    mind, _ = flow(object())
    assert mind.think("What is a tree?")["text"] == "answered with no model"


def test_a_model_that_fails_ends_in_a_message_and_how_to_set_one_up():
    got = flow(Vendor(RuntimeError("401 unauthorised")))[0].think("What is a tree?")
    assert got["text"] == "" and got["results"][0]["unavailable"] == "the model" and "Claude CLI" in got["results"][0]["how"]
    assert got["stopped"] == "unavailable"


def test_the_check_reads_the_reply_against_the_record():
    vendor = Vendor(calls("search-the-web", query="x"), says("See [Download Python](https://www.python.org/downloads/)."))
    flow(vendor, Tools(search_the_web=Search()))[0].think("Search for x")
    assert vendor.asked >= 1
