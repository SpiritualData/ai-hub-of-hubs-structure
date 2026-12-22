"""Arms of Continue a path from kept outputs. ``kept_by_digest``: every output is kept under a digest of what fed it, so a stop, a crash or a changed answer runs only what is new. ``start_over``: the
path runs from the start each time. No model is called here: the steps are the caller's.

The rules, in one place:
- An output is kept under its step, version, inputs, question and the VALUES of the steps it needs. A step whose needs come out the same is therefore not run again, whatever changed above them.
- Everything that does not have to wait runs first, and a person is then asked once, for everything Limit confirmations along a path says must be asked now.
- A person's answer stands. It is not run again, and when something under it changed it is named in ``check_again``.
- A step that writes is claimed before it runs. A claim with no result means a crash: the step's own ``check`` says whether the write happened, and without one a person does. It is never run on a guess.
- When what fed a finished write changes, the write is revised, or undone and made again, or, when the step can do neither, left as it is and named in ``stuck``."""
import json
import time
import uuid
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Set

from esoi import implementation
from esoi.runtime.reuse_outputs import reuse

from hubofhubs.consciousness.judgment_calls.path_confirmations.interface import ConfirmationLimiting
from hubofhubs.consciousness.judgment_calls.path_confirmations.limiting import BatchedAndLearned
from hubofhubs.intelligence.mind.kept_path.interface import KeptOutputs, NothingHappened, PathResult, PathStep
from hubofhubs.intelligence.mind.kept_path.stores import MemoryKept

LEASE_SECONDS = 900.0      # how long a claimed write is taken to be still running in another run
STARTED, DONE, UNKNOWN, CLEAR = "started", "done", "unknown", "clear"
HAPPENED, DO_IT, LEAVE = "it-happened", "do-it", "leave"
ASKED = "path:asked"


def in_order(steps: Sequence[PathStep]) -> List[PathStep]:
    """The steps with every need before what needs it. A ValueError for a repeated id, an unknown need, a circle, or a step that both asks and writes."""
    by_id = {s.step_id: s for s in steps}
    if len(by_id) != len(steps):
        raise ValueError("each step of a path has its own id")
    for s in steps:
        if unknown := [n for n in s.needs if n not in by_id]:
            raise ValueError(f"{s.step_id} needs {', '.join(unknown)}, which this path does not have")
        if s.question and s.writes:
            raise ValueError(f"{s.step_id} both answers a question and writes: make them two steps, so the answer can be confirmed before the write")
    placed: Dict[str, PathStep] = {}
    while len(placed) < len(steps):
        ready = [s for s in steps if s.step_id not in placed and all(n in placed for n in s.needs)]
        if not ready:
            raise ValueError("the steps need each other in a circle: " + ", ".join(s.step_id for s in steps if s.step_id not in placed))
        placed.update((s.step_id, s) for s in ready)
    return list(placed.values())


def as_answer(output: Any) -> Dict[str, Any]:
    """What a question step returned; anything that is not the shape is an answer with no certainty."""
    return dict(output) if isinstance(output, Mapping) and "value" in output else {"value": output, "sure": None, "source": "inferred"}


def same(one: Any, other: Any) -> bool:
    if isinstance(one, str) and isinstance(other, str):
        return " ".join(one.split()).casefold() == " ".join(other.split()).casefold()
    return one == other


class Walk:
    """One run of one path."""

    def __init__(self, arm: "KeptByDigest", path: str, steps: Sequence[PathStep], person: str):
        self.arm, self.store, self.path, self.person = arm, arm.store, path, person
        self.steps = in_order(steps)
        self.by_id = {s.step_id: s for s in self.steps}
        for s in self.steps:
            json.dumps(s.inputs)      # a TypeError here: an output cannot be kept under something that is not data
        self.rows: Dict[str, Dict[str, Any]] = {k: dict(v) for k, v in self.store.read(path).items()}
        self.values: Dict[str, Any] = {}
        self.answers: Dict[str, Dict[str, Any]] = {}      # the AI's answers a person has not settled
        self.ran: List[str] = []
        self.reused: List[str] = []
        self.check_again: List[str] = []
        self.stuck: Dict[str, Dict[str, Any]] = {}
        self.busy: Set[str] = set()
        self.failed: Dict[str, str] = {}
        self.told: Dict[str, Any] = {}

    # -- rows ----------------------------------------------------------------------------------------------------------------

    def put(self, slot: str, row: Mapping[str, Any]) -> None:
        kept = dict(row, stamp=uuid.uuid4().hex, at=self.arm.clock())
        self.store.put(self.path, slot, kept)
        self.rows[slot] = kept

    def claim(self, slot: str, row: Mapping[str, Any]) -> bool:
        kept = dict(row, stamp=uuid.uuid4().hex, at=self.arm.clock())
        if self.store.claim(self.path, slot, kept, self.rows.get(slot)):
            self.rows[slot] = kept
            return True
        return False

    def digest_of(self, step: PathStep) -> str:
        return reuse.digest(step.step_id, step.version, step.inputs, step.question, {n: reuse.digest(self.values[n]) for n in step.needs})

    # -- a person's answers --------------------------------------------------------------------------------------------------

    def history(self) -> Dict[str, Dict[str, int]]:
        return {topic: dict(row) for topic, row in self.store.read(f"person:{self.person}").items()} if self.person else {}

    def take(self, answers: Mapping[str, Any]) -> None:
        for step_id, value in answers.items():
            step = self.by_id.get(step_id)
            if step is None:
                raise ValueError(f"{step_id} is not a step of this path")
            if step.writes:
                if value not in (HAPPENED, DO_IT, LEAVE):
                    raise ValueError(f"{step_id} writes: say {HAPPENED}, {DO_IT} or {LEAVE}")
                self.told[step_id] = value
                continue
            if not step.question:
                raise ValueError(f"{step_id} asks no question")
            before = self.rows.get(f"{step_id}:answer")
            shown = (self.rows.get(f"{step_id}:shown") or {})
            self.put(f"{step_id}:answer", {"status": DONE, "value": value, "under": shown.get("under", "")})
            if self.person and shown and before is None:      # the first answer to what was shown is what it teaches; a later change of mind is counted against the AI's answer below
                self.learn(step, same(value, shown.get("value")))
            elif self.person and shown and before is not None and same(before.get("value"), shown.get("value")) and not same(value, before.get("value")):
                self.learn(step, False)

    def learn(self, step: PathStep, kept: bool) -> None:
        topic = step.topic or step.step_id
        row = self.arm.limiter.learned(self.history(), topic, kept)[topic]
        self.store.put(f"person:{self.person}", topic, row)

    # -- running -------------------------------------------------------------------------------------------------------------

    def above(self, step: PathStep) -> Set[str]:
        """Every unsettled AI answer that reaches this step. One a person settled lets nothing through."""
        out: Set[str] = set()
        for need in step.needs:
            if f"{need}:answer" in self.rows and self.by_id[need].question:
                continue
            if need in self.answers:
                out.add(need)
            out |= self.above(self.by_id[need])
        return out

    def dependents(self, step_id: str) -> List[Dict[str, Any]]:
        return [{"id": s.step_id, "harm": s.harm} for s in self.steps if step_id in self.above(s)]

    def sweep(self, held: Mapping[str, Sequence[str]], judged: Set[str]) -> bool:
        """Runs every step that has what it needs and does not wait. True when something new came out."""
        waits = {i for ids in held.values() for i in ids}
        new = False
        for step in self.steps:
            i = step.step_id
            if i in self.values or i in self.failed or i in waits or i in self.stuck or i in self.busy or any(n not in self.values for n in step.needs) or self.above(step) - judged:
                continue
            under = self.digest_of(step)
            try:
                if step.question and f"{i}:answer" in self.rows:
                    row = self.rows[f"{i}:answer"]
                    self.values[i] = row["value"]
                    if row.get("under") and row["under"] != under:
                        self.check_again.append(i)
                elif step.writes:
                    self.write(step, under)
                else:
                    self.compute(step, under)
            except Exception as error:      # noqa: BLE001  one step that fails stops what needs it, and what was done stays kept
                self.failed[i] = f"{type(error).__name__}: {error}"
            new = new or i in self.values
        return new

    def compute(self, step: PathStep, under: str) -> None:
        slot = f"{step.step_id}:out:{under}"
        row = self.rows.get(slot)
        if row is None:
            output = step.run({n: self.values[n] for n in step.needs})
            self.put(slot, {"status": DONE, "output": output})
            self.ran.append(step.step_id)
        else:
            output = row["output"]
            self.reused.append(step.step_id)
        if step.question:
            found = as_answer(output)
            if found.get("source") != "stated":
                self.answers[step.step_id] = dict(found, under=under)
            output = found["value"]
        self.values[step.step_id] = output

    # -- writes --------------------------------------------------------------------------------------------------------------

    def finish(self, step: PathStep, under: str, output: Any, ran: bool) -> None:
        self.put(f"{step.step_id}:write", {"status": DONE, "under": under, "output": output})
        self.values[step.step_id] = output
        (self.ran if ran else self.reused).append(step.step_id)

    def stop(self, step: PathStep, why: str, choices: Sequence[str]) -> None:
        self.stuck[step.step_id] = {"id": step.step_id, "why": why, "choices": list(choices)}

    def write(self, step: PathStep, under: str) -> None:
        slot, i = f"{step.step_id}:write", step.step_id
        row = self.rows.get(slot)
        status = (row or {}).get("status", CLEAR)
        said = self.told.pop(i, "")
        if status == STARTED and self.arm.clock() - float(row.get("at") or 0) < self.arm.lease:
            self.busy.add(i)
            return
        if status in (STARTED, UNKNOWN):      # a run ended while it was writing
            made = step.check({n: self.values[n] for n in step.needs}) if step.check is not None else None
            if made is not None or said == HAPPENED:
                self.finish(step, row.get("under") or under, made, False)
                if row.get("under") not in (None, "", under):      # what happened was made from other values than today's
                    del self.values[i]
                    self.reused.remove(i)
                    self.change(step, under, self.rows[slot], said)
                return
            if step.check is None and said != DO_IT:
                self.stop(step, "a run ended while it was writing, so nobody knows whether it happened", (HAPPENED, DO_IT))
                return
            if row.get("previous") is not None:      # the change did not happen: what was there before still is
                self.change(step, under, dict(row["previous"]), said, again=True)
                return
            status = CLEAR
        if status == DONE and row.get("under") == under:
            self.values[i] = row.get("output")
            self.reused.append(i)
        elif status == DONE:
            self.change(step, under, row, said)
        else:
            self.make(step, under, lambda values: step.run(values))

    def make(self, step: PathStep, under: str, act: Callable[[Mapping[str, Any]], Any], previous: Optional[Mapping[str, Any]] = None) -> None:
        """Claims the write, does it once and keeps what it made."""
        slot = f"{step.step_id}:write"
        if not self.claim(slot, {"status": STARTED, "under": under, "previous": previous}):
            self.busy.add(step.step_id)
            return
        try:
            output = act({n: self.values[n] for n in step.needs})
        except NothingHappened:
            self.put(slot, previous or {"status": CLEAR})
            raise
        except Exception:
            self.put(slot, {"status": UNKNOWN, "under": under, "previous": previous})
            raise
        self.finish(step, under, output, True)

    def change(self, step: PathStep, under: str, row: Mapping[str, Any], said: str, again: bool = False) -> None:
        """What fed a finished write is different now."""
        before = {"status": DONE, "under": row.get("under"), "output": row.get("output")}
        if said == LEAVE:
            self.finish(step, under, row.get("output"), False)
        elif step.revise is not None:
            self.make(step, under, lambda values: step.revise(row.get("output"), values), before)
        elif step.undo is not None:
            self.make(step, under, lambda values: step.undo(row.get("output")), before)
            if step.step_id in self.values:      # taken back: from here it is a write like any other
                del self.values[step.step_id]
                self.ran.remove(step.step_id)
                self.put(f"{step.step_id}:write", {"status": CLEAR})
                self.make(step, under, lambda values: step.run(values))
        elif said == DO_IT:
            self.make(step, under, lambda values: step.run(values))
        else:
            self.stop(step, "it was already done with the earlier answer, and it cannot be changed or taken back from here", (LEAVE, DO_IT))

    # -- asking --------------------------------------------------------------------------------------------------------------

    def interruptions(self) -> int:
        batches = (self.rows.get(ASKED) or {}).get("batches") or []
        still_open = bool(batches) and any(i in self.answers for i in batches[-1])
        return len(batches) - (1 if still_open else 0)

    def note_asked(self, asks: Sequence[Mapping[str, Any]]) -> None:
        ids = [i for a in asks for i in a["ids"]]
        batches = [list(b) for b in (self.rows.get(ASKED) or {}).get("batches") or []]
        if batches and any(i in self.answers for i in batches[-1]):
            joined = batches[-1] + [i for i in ids if i not in batches[-1]]
            if joined == batches[-1]:
                return
            batches[-1] = joined
        else:
            batches.append(ids)
        self.put(ASKED, {"batches": batches})

    def shown(self, entries: Sequence[Mapping[str, Any]]) -> None:
        for step_id in (i for e in entries for i in e["ids"]):
            found = self.answers[step_id]
            row = self.rows.get(f"{step_id}:shown") or {}
            if row.get("under") != found["under"] or row.get("value") != found.get("value"):
                self.put(f"{step_id}:shown", {"value": found.get("value"), "under": found["under"]})

    def go(self) -> PathResult:
        history, interruptions = self.history(), self.interruptions()
        held: Mapping[str, Sequence[str]] = {}
        judged: Set[str] = set()
        choice: Mapping[str, Any] = {"ask": [], "later": [], "holds": {}}
        while True:
            new = self.sweep(held, judged)
            if not new and judged >= set(self.answers):
                break
            pending = [{"id": i, "topic": self.by_id[i].topic or i, "question": self.by_id[i].question, "answer": a, "dependents": self.dependents(i)} for i, a in self.answers.items()]
            choice = self.arm.limiter.choose(pending, history, interruptions)
            held, judged = choice["holds"], set(self.answers)
        asks, later = list(choice["ask"]), list(choice["later"])
        self.shown(asks + later)
        if asks:
            self.note_asked(asks)
        status = "failed" if self.failed else "waiting" if asks or self.stuck or choice.get("waiting") else "busy" if self.busy else "done"
        behind = [slot[:-len(":write")] for slot, row in self.rows.items() if slot.endswith(":write") and row.get("status") == DONE and slot[:-len(":write")] not in self.by_id]
        return PathResult(status, dict(self.values), self.ran, self.reused, asks, later, self.check_again, list(self.stuck.values()),
                          [s.step_id for s in self.steps if s.step_id not in self.values], behind, "; ".join(f"{i}: {e}" for i, e in self.failed.items()))


@implementation("continue-a-path-from-kept-outputs", "kept_by_digest")
class KeptByDigest:
    """Keeps every output under a digest of what fed it and every write under a claim, runs all that does not wait, asks once, and goes on from there with the person's answers."""
    REQUIRES = ()     # the steps and the store are the caller's

    def __init__(self, store: Optional[KeptOutputs] = None, limiter: Optional[ConfirmationLimiting] = None, clock: Callable[[], float] = time.time, lease: float = LEASE_SECONDS):
        self.store, self.limiter, self.clock, self.lease = store if store is not None else MemoryKept(), limiter or BatchedAndLearned(), clock, lease

    def carry_on(self, path: str, steps: Sequence[PathStep], answers: Optional[Mapping[str, Any]] = None, person: str = "") -> PathResult:
        walk = Walk(self, path, steps, person)
        walk.take(answers or {})
        return walk.go()


@implementation("continue-a-path-from-kept-outputs", "start_over")
class StartOver:
    """Keeps only the person's answers and runs every step again each time: what a stopped run costs when nothing is kept."""
    REQUIRES = ()     # nothing

    def __init__(self, store: Optional[KeptOutputs] = None, limiter: Optional[ConfirmationLimiting] = None, clock: Callable[[], float] = time.time, lease: float = LEASE_SECONDS):
        self.said: Dict[str, Dict[str, Any]] = {}
        self.limiter, self.clock, self.lease = limiter, clock, lease

    def carry_on(self, path: str, steps: Sequence[PathStep], answers: Optional[Mapping[str, Any]] = None, person: str = "") -> PathResult:
        kept = self.said.setdefault(path, {})
        kept.update(answers or {})
        ids = {s.step_id for s in steps if s.question}
        arm = KeptByDigest(MemoryKept(), self.limiter, self.clock, self.lease)
        return arm.carry_on(path, steps, {i: v for i, v in kept.items() if i in ids}, person)
