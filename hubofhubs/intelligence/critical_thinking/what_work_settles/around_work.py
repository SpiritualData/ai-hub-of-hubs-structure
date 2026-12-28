"""What puts Specify what work settles around any piece of work, so that no one asks for it: ``Specified`` binds it to one place, for the request flow, and ``SpecifiedSession`` wraps a session harness.

Both start from the same two moments: what bears on the request is read before, and what the work settled is written after. Neither ever fails or delays the work itself: what goes wrong here is
logged, and the work goes on as it would without."""
from __future__ import annotations

import logging
import subprocess
import threading
from concurrent.futures import Future, ThreadPoolExecutor, TimeoutError as TooLate
from dataclasses import dataclass, replace
from typing import Any, Callable, Mapping, Sequence, Tuple

from hubofhubs.consciousness.ai_session_experience.session_events import Finished, RunStarted, SessionEvent, Step
from hubofhubs.world.tools.delegated_agent_sessions.run_context import RunContext, attach, runner_of
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

log = logging.getLogger("hubofhubs.what_work_settles")
WAIT_SECONDS = 45.0               # how long something that is being kept is waited for, so that nothing is kept without a word
STEP_ID = "specify-what-work-settles"
KEPT, OFFERED = "settled_now", "settled_offered"      # what becomes of what this work settles, by the brief part that tells the worker: kept beside it, or offered for their yes; empty where nothing is
NOT_KEPT = "settled_off"                                # nothing is kept here: the worker then offers no such thing either
APART = "settled_apart"                                 # the same for the check of the answer, which would otherwise ask the session to see to it
OFF = "off"                                            # keeping is switched off by AHOHS_KEEP=off for one run, or by `git config ahohs.keep off` for a repository (with --global, everywhere)
OFFERED_BESIDE = "settled_offered_beside"               # the same where the offer is made beside the work and the worker need not see to it


@dataclass(frozen=True)
class Specified:
    """The specifications of one place and who reads and writes them. ``subject`` is the place's own id where its location holds several (a quest)."""
    specifying: Any                # a WorkSpecifying
    source: Any                    # a RecordsSource
    subject: str = ""
    reads_only: bool = False
    draft: Any = None              # where changes wait for their yes: makes a RecordsSource that writes nothing, whose ``offer(lines)`` puts what it holds up for that yes and says whether it could
    wait_seconds: float = WAIT_SECONDS      # how long a finished reply waits to know whether there is anything to keep; when there is, it waits until that is written

    def bearing(self, request: str, settles: str = KEPT) -> str:
        """What is specified that bears on the request and, by ``settles``, whether the worker has to see to what this work settles."""
        return "\n\n".join(text for text in (self.found(request), self.told(settles)) if text)

    def told(self, settles: str) -> str:
        """What the worker is told of whether this work's settling is theirs to see to."""
        return brief_text(NOT_KEPT if self.reads_only else OFFERED_BESIDE if settles == OFFERED and self.draft is not None else settles) if settles else ""

    def found(self, request: str) -> str:
        """What is specified that bears on the request, empty where nothing is."""
        try:
            return str(self.specifying.bearing(self.source, request))
        except Exception:      # noqa: BLE001  what can't be read is not known, and the work goes on
            log.warning("the specifications could not be read", exc_info=True)
            return ""

    def settle(self, said: Mapping[str, Any], settles: str = KEPT) -> Tuple[str, ...]:
        """One plain line for each thing specified, or for each thing put up for their yes."""
        if self.reads_only or not settles or (settles == OFFERED and self.draft is None):
            return ()
        try:
            source = self.draft() if settles == OFFERED else self.source
            answer = self.specifying.settle(source, {"subject": self.subject, **said})
            if settles == OFFERED and answer.get("kept") and not source.offer(tuple(answer["kept"])):
                log.warning("what was settled could not be put up for their yes")
                return ()
        except Exception:      # noqa: BLE001
            log.warning("what was settled could not be specified", exc_info=True)
            return ()
        for line in answer.get("refused") or ():
            log.info("not specified: %s", line)
        note = str(getattr(source, "started", "") or "") if answer.get("kept") and settles == KEPT else ""      # where a place had no specifications, that it has them now
        return (*(answer.get("kept") or ()), *([note] if note else []))

    def fitting(self, reply: str, kept: Sequence[str]) -> str:
        """The reply as it can stand above what was kept: written before that was known, it may say that nothing was. As it is where that can't be told."""
        if not (reply.strip() and kept and hasattr(self.specifying, "fitting")):
            return reply
        try:
            return str(self.specifying.fitting(reply, kept))
        except Exception:      # noqa: BLE001
            log.warning("the reply could not be read against what was kept", exc_info=True)
            return reply

    def beside(self, said: Mapping[str, Any], settles: str = KEPT) -> "Beside":
        """Settle while the reply is being made, so that it costs the person no waiting; the answer gives the lines once they are there."""
        return Beside(self, said, settles)


class Beside:
    """One settling beside a reply. Called, it gives its lines: a request that settles nothing is waited for shortly, and what is being kept until it is there to be told. ``drop`` is for a turn the
    person stopped: what is not being written yet is not written any more, and what was is told."""

    def __init__(self, specified: Specified, said: Mapping[str, Any], settles: str):
        self.specified, self.noticed, self.dropped = specified, threading.Event(), threading.Event()
        pool = ThreadPoolExecutor(max_workers=1, thread_name_prefix=STEP_ID)
        self.future: Future = pool.submit(specified.settle, {**said, "noticed": self.noticed.set, "dropped": self.dropped.is_set}, settles)
        pool.shutdown(wait=False)

    def __call__(self) -> Tuple[str, ...]:
        try:
            return self.future.result(timeout=self.specified.wait_seconds)
        except TooLate:
            if not self.noticed.is_set():      # nothing to tell by now: what would still come is not written unseen
                self.dropped.set()
                if not self.noticed.is_set():
                    return ()
        try:
            return self.future.result(timeout=WAIT_SECONDS)
        except TooLate:
            log.warning("what was settled is still being written, and is not told beside this reply")
            return ()

    def stop(self) -> None:
        """Start to write nothing more, without waiting for what is being written."""
        self.dropped.set()

    def drop(self) -> Tuple[str, ...]:
        self.stop()
        return self() if self.noticed.is_set() else ()


def keeps(folder: str) -> bool:
    """Whether what work settles may be written here. On, unless the person switched it off; what is specified already is read either way."""
    from hubofhubs.self.assembler.resolution import process_environment
    if str(process_environment().get("AHOHS_KEEP") or "").strip().lower() == OFF:
        return False
    try:
        found = subprocess.run(["git", "-C", folder, "config", "--get", "ahohs.keep"], capture_output=True, text=True, timeout=10, check=False).stdout
    except (OSError, subprocess.SubprocessError):      # no git: nothing was switched off by it
        return True
    return found.strip().lower() not in (OFF, "false", "no")


def specified_in(folder: str, specifying: Any = None) -> Specified:
    """The specifications of a folder, read and written by ``specifying``, by default the first implementation with the hub's own model caller."""
    from hubofhubs.intelligence.critical_thinking.esoi_application.folder_specifications import FolderSpecifications
    if specifying is None:
        from hubofhubs.intelligence.critical_thinking.what_work_settles.settle import OneReadingThenTheWriter

        def ask(prompt: str, tier: str) -> str:
            import hubofhubs
            return str(hubofhubs.run("send-model-calls-through-one-path", {"prompt": prompt, "tier": tier}))
        specifying = OneReadingThenTheWriter(ask=ask)
    return Specified(specifying, FolderSpecifications(folder), reads_only=not keeps(folder))


def kept_line(kept: Sequence[str]) -> str:
    """What a person is told of it, in one short block; empty when nothing was kept."""
    if not kept:
        return ""
    return "Kept for next time: " + kept[0] if len(kept) == 1 else "Kept for next time:\n" + "\n".join(f"- {line}" for line in kept)


class SpecifiedSession:
    """``Harness`` over another harness: a session starts from what is specified in its folder, and what it settles is specified before it ends."""

    def __init__(self, harness: Any, specified: Specified):
        self.harness, self.specified, self.turns = harness, specified, []      # the turns of this conversation, so that "yes, always that one" can be understood
        self.name, self.capabilities = harness.name, harness.capabilities

    def __getattr__(self, name: str) -> Any:
        if name in ("harness", "specified", "turns"):
            raise AttributeError(name)
        return getattr(self.harness, name)

    def start(self, goal: str, sink: Callable[[SessionEvent], None], resume_session_id: str = "") -> Finished:
        runner = runner_of(self.harness)
        given = getattr(runner, "run_context", None)
        words = ((given.original or given.now) if given is not None else "") or goal      # a wrapper outside this one may have added to the goal
        found = self.specified.found(words)
        bearing = "\n\n".join(text for text in (found, self.specified.told(KEPT)) if text)
        notes = "\n\n".join(text for text in (given.notes if given is not None else "", bearing) if text)
        attach(self.harness, RunContext(original="" if resume_session_id else words, now=words, notes=notes, apart="" if self.specified.reads_only else brief_text(APART), holds=bearing))
        ended = []

        def shown(event: SessionEvent) -> None:
            if isinstance(event, Finished):      # held until what it settled is part of its report
                ended.append(event)
                return
            sink(replace(event, goal=goal) if isinstance(event, RunStarted) else event)
            if isinstance(event, RunStarted) and found:
                sink(Step(step_id=STEP_ID, kind="read", label="what is already specified here", state="done"))

        result = self.harness.start(goal + ("\n\n" + bearing if bearing else ""), shown, resume_session_id)
        attach(self.harness, RunContext())      # the next turn has words of its own
        final = ended[-1] if ended else result
        if not resume_session_id:
            self.turns = []
        kept = self.specified.settle({"words": words, "report": final.report, "conversation": tuple(self.turns)}) if final.outcome != "stopped" else ()
        self.turns += [{"by": "person", "text": words}, {"by": "assistant", "text": final.report}]
        if kept:
            final = replace(final, report="\n\n".join(text for text in (self.specified.fitting(final.report, kept), kept_line(kept)) if text))
        if ended:
            sink(final)
        return final

    def control(self, control: Any) -> bool:
        return self.harness.control(control)

