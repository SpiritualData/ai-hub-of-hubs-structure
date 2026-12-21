"""Gate a piece before it is handed on: the kind of step comes from the solution that does the piece, the report is ranked for the person and the decision is Judgment Calls'."""
import pytest

from hubofhubs.intelligence.mind.delegation.gate import RiskThenJudgment
from hubofhubs.intelligence.mind.flow import MindComposition
from hubofhubs.intelligence.mind.planner.replan import PlanAgainWhatFailed
from hubofhubs.self.steps import step_action_of


class Watch:
    def __init__(self, fail=False):
        self.digests, self.fail = [], fail

    def digest(self, **fields):
        self.digests.append(fields)
        return fields["plan_goal"]

    def watch(self, digest, model="", person="", weights=None, handled=(), evidence=None):
        if self.fail:
            raise RuntimeError("no watch")
        return {"severity": "high" if "delete" in digest else "none", "reason": ""}


class Judgment:
    def __init__(self, answer=None):
        self.seen, self.answer = [], answer

    def decide(self, signal, person="", context=None):
        self.seen.append((signal, person, context))
        return self.answer if self.answer is not None else {"decision": "ask" if signal["severity"] == "high" else "proceed"}


@pytest.mark.parametrize("solution, action", [("search-the-web", "search"), ("bring-in-public-science", "search"), ("read-files-within-a-folder", "read"), ("edit-files-as-asked", "update"),
                                              ("operate-connected-systems", "execute"), ("delegate-work-to-agent-sessions", "execute"), ("define-each-parts-role", "read"),
                                              ("write-the-response", "answer"), ("a-solution-that-declares-none", "execute")])
def test_what_kind_of_step_a_piece_is_comes_from_the_solution_that_does_it(solution, action):
    assert step_action_of(solution) == action


def test_the_action_of_each_worker_is_read_from_the_piece_s_own_solution_and_a_piece_with_no_worker_is_an_answer():
    watch = Watch()
    gate = RiskThenJudgment(watch, Judgment())
    gate.gate({"piece": "read it", "tool": "read-files-within-a-folder"}, request="r")
    gate.gate({"piece": "say it", "tool": ""}, request="r")
    gate.gate({"piece": "run it", "tool": "an-unknown-worker"}, request="r")
    assert [d["plan_action"] for d in watch.digests] == ["read", "answer", "execute"]


def test_a_risky_piece_is_asked_about_with_the_decision_that_carries_the_class_to_remember():
    judge = Judgment({"decision": "ask", "risk_class": "deletion"})
    got = RiskThenJudgment(Watch(), judge).gate({"piece": "delete the backups", "tool": "edit-files-as-asked"}, person="p1", handled=["sending"])
    assert (got["refused"], got["decided"]["risk_class"]) == ("asked", "deletion") and judge.seen[0][1:] == ("p1", {"handled": ["sending"]})


def test_a_safe_piece_proceeds_and_the_steps_taken_are_returned():
    got = RiskThenJudgment(Watch(), Judgment()).gate({"piece": "read it", "tool": "read-files-within-a-folder"})
    assert got["refused"] == "" and got["decision"] == "proceed" and [s.solution for s in got["taken"]] == ["signal-risks-before-risky-steps", "decide-when-to-ask-a-person"]


def test_no_check_and_no_decision_are_never_a_yes():
    assert RiskThenJudgment(Watch(fail=True), Judgment()).gate({"piece": "x"})["refused"] == "risk could not be checked"

    class Silent:
        def decide(self, signal, person="", context=None):
            raise RuntimeError("no judgment")
    assert RiskThenJudgment(Watch(), Silent()).gate({"piece": "x"})["refused"] == "no decision could be made"


def test_it_is_a_specialization_of_judgment_calls_and_decide_passes_through():
    judge = Judgment({"decision": "decline"})
    assert RiskThenJudgment(Watch(), judge).decide({"severity": "high"}, "p") == {"decision": "decline"}
    from hubofhubs.consciousness.judgment_calls.interface import JudgmentCalling
    from hubofhubs.intelligence.mind.delegation.interface import PieceGating
    assert issubclass(PieceGating, JudgmentCalling)


def test_the_mind_holds_no_table_of_its_own_and_hands_on_only_what_the_gate_allowed():
    class Planner:
        def plan(self, request, context=None, target=None, guidance=None, unmet=None):
            return [{"piece": "read it", "tool": "read-files-within-a-folder"}, {"piece": "delete the old backups", "tool": "edit-files-as-asked"}]

    class Delegation:
        def __init__(self):
            self.handed = []

        def delegate(self, pieces, authority=None, budget=None, cancelled=None, context=None):
            self.handed += [p["piece"] for p in pieces]
            return [{"piece": p["piece"], "text": "done", "items": []} for p in pieces]

    class Writer:
        def write(self, results, profile=None):
            return "; ".join(r["piece"] for r in results)

    class Intake:
        def take(self, request, prepared=None, outside=None, instructions=None):
            return {"view": request}
    delegation = Delegation()
    out = MindComposition(Intake(), Planner(), delegation, Writer(), RiskThenJudgment(Watch(), Judgment()), PlanAgainWhatFailed(Planner())).think("tidy up", authority={"person": "p1"})
    assert delegation.handed == ["read it"] and out["results"][-1]["refused"] == "asked"
    import hubofhubs.intelligence.mind.flow as flow
    assert not hasattr(flow, "ACTION_OF_TOOL") and not hasattr(flow, "failed_pieces")
