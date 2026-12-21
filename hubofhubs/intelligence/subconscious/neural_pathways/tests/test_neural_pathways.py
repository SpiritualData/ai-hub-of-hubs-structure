"""Neural Pathways: steps learned from similar earlier requests that met their goal, laid down by repetition and faded by disuse."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5]))
from hubofhubs.api import NoPathway, Pathing, StrengthenedPaths  # noqa: E402

READ = {"kind": "read", "name": "events", "args": {"day": "tomorrow", "calendar": "main"}}
SAME_READ_OTHER_ORDER = {"kind": "read", "name": "events", "args": {"calendar": "main", "day": "tomorrow"}}
TOOL = {"kind": "tool", "name": "create_task", "args": {"title": "prepare"}}
REQUEST = "what does my schedule look like tomorrow"


def past(request, steps, met=True, age_days=2, **extra):
    return {"request": request, "steps": steps, "met": met, "age_days": age_days, **extra}


def two_successes(steps=(READ,)):
    return [past("what is on my schedule tomorrow", list(steps)), past("what is my schedule tomorrow", list(steps), age_days=4)]


def test_both_arms_satisfy_the_interface():
    assert isinstance(StrengthenedPaths(), Pathing) and isinstance(NoPathway(), Pathing)
    assert NoPathway(two_successes()).pathway(REQUEST) == []


def test_a_step_repeated_in_two_similar_successes_is_offered_with_its_args_as_recorded_and_its_support():
    got = StrengthenedPaths(two_successes()).pathway(REQUEST)
    assert len(got) == 1 and got[0]["kind"] == "read" and got[0]["name"] == "events" and got[0]["args"] == READ["args"]
    assert got[0]["seen"] == 2 and got[0]["strength"] > 0 and set(got[0]) == {"kind", "name", "args", "strength", "seen", "why"}


def test_one_exploratory_read_is_never_replayed():
    assert StrengthenedPaths([two_successes()[0]]).pathway(REQUEST) == []


def test_identical_steps_merge_whatever_the_order_of_their_args():
    history = [past("what is on my schedule tomorrow", [READ]), past("what is my schedule tomorrow", [SAME_READ_OTHER_ORDER])]
    got = StrengthenedPaths(history).pathway(REQUEST)
    assert len(got) == 1 and got[0]["seen"] == 2


def test_failed_runs_take_strength_away_and_a_step_only_failed_runs_took_is_never_offered():
    only_failed = [past("what is on my schedule tomorrow", [TOOL], met=False), past("what is my schedule tomorrow", [TOOL], met=False)]
    assert StrengthenedPaths(only_failed).pathway(REQUEST) == []
    mixed = two_successes((READ,)) + [past("what is the schedule tomorrow", [READ], met=False, age_days=1)] * 3
    assert StrengthenedPaths(mixed).pathway(REQUEST) == []


def test_old_use_fades_out_while_recent_use_stays():
    old = [past("what is on my schedule tomorrow", [TOOL], age_days=200), past("what is my schedule tomorrow", [TOOL], age_days=220)]
    got = StrengthenedPaths(two_successes() + old).pathway(REQUEST)
    assert [s["kind"] for s in got] == ["read"]


def test_a_dissimilar_request_leaks_nothing():
    assert StrengthenedPaths(two_successes()).pathway("translate this invoice into French") == []


def test_reads_rank_before_tool_calls_at_equal_strength_and_the_limit_bounds_the_list():
    arm = StrengthenedPaths(two_successes((TOOL, READ)))
    assert [s["kind"] for s in arm.pathway(REQUEST)] == ["read", "tool"]
    assert len(arm.pathway(REQUEST, limit=1)) == 1 and arm.pathway(REQUEST, limit=0) == []


def test_an_entry_from_another_scope_is_ignored_and_untagged_entries_serve_every_scope():
    other = [past(e["request"], e["steps"], scope_tags=["project-b"]) for e in two_successes()]
    assert StrengthenedPaths(other, scope_tags=["project-a"]).pathway(REQUEST) == []
    assert len(StrengthenedPaths(other, scope_tags=["project-b", "x"]).pathway(REQUEST)) == 1
    assert len(StrengthenedPaths(other).pathway(REQUEST)) == 1          # the turn names no scope
    assert len(StrengthenedPaths(two_successes(), scope_tags=["project-a"]).pathway(REQUEST)) == 1     # the entries name none
    mixed = [past(e["request"], e["steps"], scope_tags=["project-a"]) for e in two_successes()] + other
    assert StrengthenedPaths(mixed, scope_tags=["project-a"]).pathway(REQUEST)[0]["seen"] == 2


class Silent:
    def offer(self, request, limit=5):
        return []


def test_the_subconscious_offers_the_pathway_as_a_supporting_step_that_cannot_fail_the_answer():
    from hubofhubs.intelligence.subconscious.card_recall import CardRecall

    class Broken:
        def pathway(self, request, limit=4):
            raise RuntimeError("log unreadable")

    class Held:
        def corpus(self):
            return {}

        def read(self, query, limit=5):
            return []

        def keep(self, *args, **kwargs):
            return None

    recall = CardRecall(Held(), None, Silent(), Silent(), pathways=Broken())
    steps = {s["solution"]: s for s in recall.prepare(REQUEST)["steps"]}
    assert steps["offer-steps-that-similar-requests-needed"]["status"] == "unavailable"

