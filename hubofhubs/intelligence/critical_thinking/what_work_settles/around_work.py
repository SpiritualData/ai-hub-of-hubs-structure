"""What puts Specify what work settles around any piece of work, so that no one asks for it: ``Specified`` binds it to one place, for the request flow, and ``SpecifiedSession`` wraps a session harness.

Both start from the same two moments: what bears on the request is read before, and what the work settled is written after. Neither ever fails or delays the work itself: what goes wrong here is
logged, and the work goes on as it would without."""
from __future__ import annotations

import logging
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass, replace
from typing import Any, Callable, Mapping, Sequence, Tuple

from hubofhubs.consciousness.ai_session_experience.session_events import Finished, RunStarted, SessionEvent, Step
from hubofhubs.world.tools.delegated_agent_sessions.run_context import RunContext, attach, runner_of
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

log = logging.getLogger("hubofhubs.what_work_settles")
WAIT_SECONDS = 45.0
STEP_ID = "specify-what-work-settles"
KEPT, OFFERED = "settled_now", "settled_offered"      # what becomes of what this work settles, by the brief part that tells the worker: kept beside it, or offered for their yes; empty where nothing is
OFFERED_BESIDE = "settled_offered_beside"               # the same where the offer is made beside the work and the worker need not see to it


@dataclass(frozen=True)
class Specified:
    """The specifications of one place and who reads and writes them. ``subject`` is the place's own id where its location holds several (a quest)."""
    specifying: Any                # a WorkSpecifying
    source: Any                    # a RecordsSource
    subject: str = ""
    reads_only: bool = False
    draft: Any = None              # where changes wait for their yes: makes a RecordsSource that writes nothing, whose ``offer(lines)`` puts what it holds up for that yes and says whether it could
    wait_seconds: float = WAIT_SECONDS      # how long a finished reply waits for what is kept beside it to be said; what comes later is still written

    def bearing(self, request: str, settles: str = KEPT) -> str:
        """What is specified that bears on the request and, by ``settles``, whether the worker has to see to what this work settles."""
        told = brief_text(OFFERED_BESIDE if settles == OFFERED and self.draft is not None else settles) if settles and not self.reads_only else ""
        try:
            return "\n\n".join(text for text in (str(self.specifying.bearing(self.source, request)), told) if text)
        except Exception:      # noqa: BLE001  what can't be read is not known, and the work goes on
            log.warning("the specifications could not be read", exc_info=True)
            return told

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
        return tuple(answer.get("kept") or ())

    def beside(self, said: Mapping[str, Any], settles: str = KEPT) -> Callable[[], Tuple[str, ...]]:
        """Settle while the reply is being made, so that it costs the person no waiting; the answer gives the lines once they are there."""
        pool = ThreadPoolExecutor(max_workers=1, thread_name_prefix=STEP_ID)
        future: Future = pool.submit(self.settle, said, settles)
        pool.shutdown(wait=False)

        def lines() -> Tuple[str, ...]:
            try:
                return future.result(timeout=self.wait_seconds)
            except Exception:      # noqa: BLE001  too late to be said beside this reply; it is still written
                return ()
        return lines


def specified_in(folder: str, specifying: Any = None) -> Specified:
    """The specifications of a folder, read and written by ``specifying``, by default the first implementation with the hub's own model caller."""
    from hubofhubs.intelligence.critical_thinking.esoi_application.folder_specifications import FolderSpecifications
    if specifying is None:
        from hubofhubs.intelligence.critical_thinking.what_work_settles.settle import TIER, OneReadingThenTheWriter

        def ask(prompt: str) -> str:
            import hubofhubs
            return str(hubofhubs.run("send-model-calls-through-one-path", {"prompt": prompt, "tier": TIER}))
        specifying = OneReadingThenTheWriter(ask=ask)
    return Specified(specifying, FolderSpecifications(folder))


def kept_line(kept: Sequence[str]) -> str:
    """What a person is told of it, in one short block; empty when nothing was kept."""
    if not kept:
        return ""
    return "Kept for next time: " + kept[0] if len(kept) == 1 else "Kept for next time:\n" + "\n".join(f"- {line}" for line in kept)


class SpecifiedSession:
    """``Harness`` over another harness: a session starts from what is specified in its folder, and what it settles is specified before it ends."""

    def __init__(self, harness: Any, specified: Specified):
        self.harness, self.specified = harness, specified
        self.name, self.capabilities = harness.name, harness.capabilities

    def __getattr__(self, name: str) -> Any:
        if name in ("harness", "specified"):
            raise AttributeError(name)
        return getattr(self.harness, name)

    def start(self, goal: str, sink: Callable[[SessionEvent], None], resume_session_id: str = "") -> Finished:
        runner = runner_of(self.harness)
        given = getattr(runner, "run_context", None)
        words = (given.original if given is not None else "") or goal      # a wrapper outside this one may have added to the goal
        bearing = self.specified.bearing(words)
        notes = "\n\n".join(text for text in (given.notes if given is not None else "", bearing) if text)
        attach(self.harness, RunContext(original="" if resume_session_id else words, notes=notes))
        ended = []

        def shown(event: SessionEvent) -> None:
            if isinstance(event, Finished):      # held until what it settled is part of its report
                ended.append(event)
                return
            sink(replace(event, goal=goal) if isinstance(event, RunStarted) else event)
            if isinstance(event, RunStarted) and bearing:
                sink(Step(step_id=STEP_ID, kind="read", label="Read what is already specified here", state="done"))

        result = self.harness.start(goal + ("\n\n" + bearing if bearing else ""), shown, resume_session_id)
        attach(self.harness, RunContext())      # the next turn has words of its own
        final = ended[-1] if ended else result
        kept = self.specified.settle({"words": words, "report": final.report}) if final.outcome != "stopped" else ()
        if kept:
            final = replace(final, report="\n\n".join(text for text in (final.report, kept_line(kept)) if text))
        if ended:
            sink(final)
        return final

    def control(self, control: Any) -> bool:
        return self.harness.control(control)

