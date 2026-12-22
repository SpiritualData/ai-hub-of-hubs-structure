"""Continue a path from kept outputs: model calls are counted, writes are counted, and the store is read again by a fresh runner each time, as a new process would."""
import json
import subprocess
import sys
import threading

import pytest

from hubofhubs.intelligence.mind.kept_path.continuing import KeptByDigest, StartOver
from hubofhubs.intelligence.mind.kept_path.interface import NothingHappened, PathStep
from hubofhubs.intelligence.mind.kept_path.stores import FolderKept, KeptAsk, MemoryKept


class World:
    """A trip in six steps: two readings, two AI answers, a plan and a booking. ``calls`` counts each step's model calls; ``booked`` is what the outside world saw."""

    def __init__(self, sure=0.5, booking="never"):
        self.calls, self.booked, self.sure, self.booking = [], [], sure, booking

    def model(self, name, make):
        def run(values):
            self.calls.append(name)
            return make(values)
        return run

    def book(self, values):
        self.booked.append(values["plan"])
        return {"booking": len(self.booked)}

    def steps(self, **extra):
        return [
            PathStep("read", self.model("read", lambda v: "wants a quiet week")),
            PathStep("pace", self.model("pace", lambda v: {"value": "slow", "sure": self.sure, "source": "inferred"}), ("read",), question="How full should a day be?", topic="trip.pace"),
            PathStep("place", self.model("place", lambda v: {"value": "coast", "sure": self.sure, "source": "inferred"}), ("read",), question="Where?", topic="trip.place"),
            PathStep("food", self.model("food", lambda v: "simple meals"), ("read",)),
            PathStep("plan", self.model("plan", lambda v: f"{v['pace']} days at the {v['place']}"), ("pace", "place")),
            PathStep("book", self.book, ("plan",), writes=True, harm=self.booking, **extra)]


@pytest.fixture(params=["memory", "folder"])
def store(request, tmp_path):
    return MemoryKept() if request.param == "memory" else FolderKept(tmp_path / "kept")


def test_a_stop_asks_once_and_going_on_calls_no_model_again(store):
    world = World()
    first = KeptByDigest(store).carry_on("trip", world.steps(), person="p")
    assert first.status == "waiting" and [a["ids"] for a in first.asks] == [["pace"], ["place"]]       # one batch
    assert sorted(world.calls) == ["food", "pace", "place", "plan", "read"] and world.booked == []      # all that can be done again ran; the booking waits
    again = KeptByDigest(store).carry_on("trip", world.steps(), person="p")
    assert again.asks == first.asks and len(world.calls) == 5                                            # asking again costs nothing
    done = KeptByDigest(store).carry_on("trip", world.steps(), {"pace": "slow", "place": "coast"}, "p")
    assert done.status == "done" and len(world.calls) == 5 and done.ran == ["book"] and world.booked == ["slow days at the coast"]
    KeptByDigest(store).carry_on("trip", world.steps(), person="p")
    assert len(world.calls) == 5 and len(world.booked) == 1


def test_a_changed_answer_runs_only_what_depends_on_it(store):
    world = World(sure=0.75, booking="noticed")
    first = KeptByDigest(store).carry_on("trip", world.steps(revise=lambda old, v: dict(old, now=v["plan"])))
    assert first.status == "done" and [a["ids"] for a in first.later] == [["pace"], ["place"]] and len(world.booked) == 1      # it can be put right, so it is confirmed afterwards
    world.calls.clear()
    kept = KeptByDigest(store).carry_on("trip", world.steps(revise=lambda old, v: dict(old, now=v["plan"])), {"pace": "slow"})
    assert world.calls == [] and kept.ran == []                                                         # confirming as it was runs nothing
    changed = KeptByDigest(store).carry_on("trip", world.steps(revise=lambda old, v: dict(old, now=v["plan"])), {"place": "hills"})
    assert world.calls == ["plan"] and changed.ran == ["plan", "book"]
    assert changed.outputs["book"] == {"booking": 1, "now": "slow days at the hills"} and len(world.booked) == 1               # the one booking was changed, not made twice


def test_a_write_that_can_only_be_taken_back_is_undone_then_made(store):
    world, undone = World(sure=0.75, booking="noticed"), []
    KeptByDigest(store).carry_on("trip", world.steps(undo=undone.append))
    got = KeptByDigest(store).carry_on("trip", world.steps(undo=undone.append), {"place": "hills"})
    assert undone == [{"booking": 1}] and world.booked == ["slow days at the coast", "slow days at the hills"] and got.status == "done"


def test_a_finished_write_that_cannot_change_is_named_and_never_repeated(store):
    world = World(sure=0.75, booking="noticed")
    KeptByDigest(store).carry_on("trip", world.steps())
    got = KeptByDigest(store).carry_on("trip", world.steps(), {"place": "hills"})
    assert got.status == "waiting" and got.stuck[0]["id"] == "book" and len(world.booked) == 1
    left = KeptByDigest(store).carry_on("trip", world.steps(), {"book": "leave"})
    assert left.status == "done" and len(world.booked) == 1
    assert KeptByDigest(store).carry_on("trip", world.steps()).status == "done"


def test_the_same_value_from_a_changed_step_stops_the_rerun(store):
    calls = []

    def path(words):
        return [PathStep("read", lambda v: calls.append("read") or "a week", inputs=words), PathStep("plan", lambda v: calls.append("plan") or "plan of " + v["read"], ("read",))]
    KeptByDigest(store).carry_on("p", path("one week"))
    KeptByDigest(store).carry_on("p", path("1 week"))
    assert calls == ["read", "plan", "read"]


def test_a_new_version_of_a_step_runs_it_again(store):
    calls = []
    for version in ("1", "1", "2"):
        KeptByDigest(store).carry_on("p", [PathStep("read", lambda v: calls.append(1) or "x", version=version)])
    assert len(calls) == 2


def crash(store, world, **extra):
    """A run that dies after the outside world saw the write and before its result was kept."""
    class Died(BaseException):
        pass

    def book(values):
        world.book(values)
        raise Died()
    steps = world.steps(**extra)
    steps[-1] = PathStep("book", book, ("plan",), writes=True, harm="noticed", **extra)
    with pytest.raises(Died):
        KeptByDigest(store, clock=lambda: 0.0).carry_on("trip", steps)


def test_a_crash_in_the_middle_of_a_write_never_repeats_it(store):
    world = World(sure=0.75, booking="noticed")
    crash(store, world)
    assert len(world.booked) == 1
    soon = KeptByDigest(store, clock=lambda: 10.0).carry_on("trip", world.steps())
    assert soon.status == "busy" and len(world.booked) == 1                                             # another run may still be at it
    late = KeptByDigest(store, clock=lambda: 5000.0).carry_on("trip", world.steps())
    assert late.status == "waiting" and late.stuck[0]["choices"] == ["it-happened", "do-it"] and len(world.booked) == 1
    told = KeptByDigest(store, clock=lambda: 5000.0).carry_on("trip", world.steps(), {"book": "it-happened"})
    assert told.status == "done" and len(world.booked) == 1 and len(world.calls) == 5


def test_a_step_that_can_look_settles_the_crash_itself(store):
    world = World(sure=0.75, booking="noticed")
    crash(store, world)
    got = KeptByDigest(store, clock=lambda: 5000.0).carry_on("trip", world.steps(check=lambda v: {"booking": 1} if world.booked else None))
    assert got.status == "done" and got.outputs["book"] == {"booking": 1} and len(world.booked) == 1


def test_a_write_that_says_nothing_happened_may_run_again(store):
    tries = []

    def send(values):
        tries.append(1)
        if len(tries) == 1:
            raise NothingHappened("no connection")
        return "sent"
    path = [PathStep("send", send, writes=True)]
    assert KeptByDigest(store).carry_on("p", path).status == "failed"
    assert KeptByDigest(store).carry_on("p", path).status == "done" and len(tries) == 2


def test_an_unknown_error_in_a_write_is_not_taken_as_not_done(store):
    tries = []

    def send(values):
        tries.append(1)
        raise TimeoutError("no reply")
    path = [PathStep("send", send, writes=True)]
    KeptByDigest(store).carry_on("p", path)
    assert KeptByDigest(store).carry_on("p", path).stuck and len(tries) == 1


def test_two_runs_at_once_write_once(store):
    made, gate = [], threading.Barrier(2)

    def send(values):
        made.append(1)
        return "sent"

    def one():
        path = [PathStep("ready", lambda v: gate.wait(5) and "" or "go"), PathStep("send", send, ("ready",), writes=True)]
        KeptByDigest(store).carry_on("p", path)
    both = [threading.Thread(target=one) for _ in range(2)]
    [t.start() for t in both]
    [t.join() for t in both]
    assert len(made) == 1


def test_a_failed_step_keeps_what_was_done(store):
    calls = []

    def path(ok):
        def plan(values):
            if not ok:
                raise RuntimeError("the model is away")
            return "plan"
        return [PathStep("read", lambda v: calls.append(1) or "x"), PathStep("plan", plan, ("read",))]
    assert KeptByDigest(store).carry_on("p", path(False)).status == "failed"
    assert KeptByDigest(store).carry_on("p", path(True)).status == "done" and len(calls) == 1


def test_a_persons_answer_stands_when_what_is_under_it_changes_and_is_named(store):
    asked = []

    def path(words):
        return [PathStep("read", lambda v: words, inputs=words), PathStep("pace", lambda v: asked.append(1) or {"value": "slow", "sure": 0.5}, ("read",), question="How full?"),
                PathStep("send", lambda v: "sent", ("pace",), writes=True, harm="never")]
    KeptByDigest(store).carry_on("p", path("a quiet week"))
    KeptByDigest(store).carry_on("p", path("a quiet week"), {"pace": "very slow"})
    got = KeptByDigest(store).carry_on("p", path("two busy weeks"))
    assert got.check_again == ["pace"] and got.outputs["pace"] == "very slow" and len(asked) == 1


def test_keeping_an_answer_teaches_and_the_next_path_asks_less(store):
    def ask_of(name):
        world = World(sure=0.5, booking="noticed")
        return KeptByDigest(store).carry_on(name, world.steps(), person="p")
    assert ask_of("trip-1").asks
    for n in range(1, 5):
        KeptByDigest(store).carry_on(f"trip-{n}", World(sure=0.5, booking="noticed").steps(), {"pace": "slow", "place": "coast"}, "p")
        ask_of(f"trip-{n + 1}")
    assert ask_of("trip-9").asks == []
    assert KeptByDigest(store).carry_on("trip-10", World(sure=0.5, booking="never").steps(), person="p").asks       # never learned away before what cannot be undone


def test_starting_over_pays_for_everything_again():
    world, arm = World(), StartOver()
    arm.carry_on("trip", world.steps())
    arm.carry_on("trip", world.steps(), {"pace": "slow", "place": "coast"})
    assert len(world.calls) == 8      # three of the five again, the two answers being the person's now


def test_a_path_that_cannot_run_says_so():
    arm = KeptByDigest()
    with pytest.raises(ValueError):
        arm.carry_on("p", [PathStep("a", lambda v: 1, ("b",)), PathStep("b", lambda v: 1, ("a",))])
    with pytest.raises(ValueError):
        arm.carry_on("p", [PathStep("a", lambda v: 1, question="q", writes=True)])
    with pytest.raises(TypeError):
        arm.carry_on("p", [PathStep("a", lambda v: 1, inputs=object())])


def test_the_folder_store_serves_another_process(tmp_path):
    code = ("import sys\nfrom hubofhubs.intelligence.mind.kept_path.continuing import KeptByDigest\nfrom hubofhubs.intelligence.mind.kept_path.interface import PathStep\n"
            "from hubofhubs.intelligence.mind.kept_path.stores import FolderKept\nran=[]\n"
            "r=KeptByDigest(FolderKept(sys.argv[1])).carry_on('p',[PathStep('read',lambda v: ran.append(1) or 'x')])\nprint(len(ran), r.outputs['read'])")
    said = [subprocess.run([sys.executable, "-c", code, str(tmp_path)], capture_output=True, text=True, check=True).stdout.split() for _ in range(2)]
    assert said == [["1", "x"], ["0", "x"]]


def test_a_store_that_cannot_be_read_stops_the_run_instead_of_writing_again(tmp_path):
    store = FolderKept(tmp_path)
    KeptByDigest(store).carry_on("p", [PathStep("send", lambda v: "sent", writes=True)])
    store.file_of("p").write_text("{ half a", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        KeptByDigest(store).carry_on("p", [PathStep("send", lambda v: "sent", writes=True)])


def test_a_kept_model_call_is_paid_once_per_prompt_and_version(store):
    paid = []
    ask = lambda prompt: paid.append(prompt) or f"answer to {prompt}"      # noqa: E731
    assert KeptAsk(ask, store, "task", "fast")("a") == "answer to a"
    second = KeptAsk(ask, store, "task", "fast")
    assert second("a") == "answer to a" and paid == ["a"] and (second.asked, second.reused) == (0, 1)
    KeptAsk(ask, store, "task", "best")("a")
    KeptAsk(ask, store, "other", "fast")("a")
    assert len(paid) == 3
    silent = KeptAsk(lambda p: "", store, "task", "fast")
    assert silent("b") == "" and KeptAsk(ask, store, "task", "fast")("b") == "answer to b"
