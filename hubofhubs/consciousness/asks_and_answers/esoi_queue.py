"""ESOI Queue: the hub's implementation of Carry an ask to a person and the answer back, over ESOI's own queue of open acts.

ESOI says what a person should decide next as data (an act with an id, a kind and choices). This arm fetches the open acts of one person (``esoi next --json --person KEY``, after checking
the pinned contract), gives each as a neutral ask, and applies a button: the open act is read again with ``esoi pending --json``, the choice is found by id, the command is rebuilt from that
record (only ``esoi`` and an allowlisted subcommand, ``--apply`` once, ``--person`` and ``--by`` the caller's key), and it runs once; a second answer to the same ask returns the first
result and runs nothing. An act that is answered in words (``acts.WORD_KINDS``) has no such button: ``reply_in_words`` takes the reply apart (``take_reply``) with the model call the caller
gives. Everything a deployment varies is a constructor parameter: the command, the import path, the folder, the time limit, the runner, the base environment, the answers
store, the classifier, the finder of solutions that exist, and ``may_decide`` (the caller's access rule lets this person decide, whoever the intent's owner is). Nothing is read from the process environment. No model call of its own. Standard library plus the hub."""
import json
import os
import threading
from typing import Any, Callable, Dict, Mapping, Optional, Sequence

from esoi import implementation

from hubofhubs.consciousness.asks_and_answers.acts import (
    CONTRACT_VERSION, DIFFERENT_TOPIC, WORD_KINDS, check_next, check_pending, choices_of, for_a_machine, asks_of, plain, rebuild, route_reply, valid_person)
from hubofhubs.consciousness.asks_and_answers.answers import FileAnswers, MemoryAnswers
from hubofhubs.consciousness.asks_and_answers.interface import AnswersStore, Classifier, Runner
from hubofhubs.consciousness.asks_and_answers.take_reply import take_reply
from hubofhubs.consciousness.asks_and_answers.ai_work import offered_after, whole_screen, work

LOCK = threading.Lock()
AS_AI = ("AI_AGENT", "asks-and-answers")      # ESOI reads who writes from this: what a program writes is marked as AI, and its screens say to reply in words


class RunResult:
    """What a runner returns: a status and the text of both streams."""

    def __init__(self, returncode: int, stdout: str = "", stderr: str = "") -> None:
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


def subprocess_runner(argv: Sequence[str], base_env: Optional[Mapping[str, str]], timeout: int) -> RunResult:
    """Run one argument list, no shell, with a time limit; a timeout or a missing program is a result, not a traceback. ``base_env`` None inherits the caller's environment."""
    import subprocess
    try:
        done = subprocess.run(list(argv), capture_output=True, text=True, timeout=timeout, env=dict(base_env) if base_env is not None else None, check=False, shell=False)
    except subprocess.TimeoutExpired:
        return RunResult(124, "", f"esoi did not answer within {timeout} seconds")
    except OSError as exc:
        return RunResult(127, "", f"esoi could not be started: {exc}")
    return RunResult(done.returncode, done.stdout or "", done.stderr or "")


def refuse(message: str, **more: Any) -> Dict[str, Any]:
    return {"ok": False, "status": "refused", "message": plain(message), **more}


@implementation("carry-an-ask-to-a-person-and-the-answer-back", "esoi_queue")
class EsoiQueue:
    """Fetch, apply once and route, over ``esoi``. ``command`` starts ESOI (default ``python3 -m esoi``), ``pythonpath`` is an ESOI checkout's import path when it is not installed, ``folder``
    the project holding ``esoi.toml``, ``base_env`` the environment the program runs in (None inherits; with a ``pythonpath`` and no ``base_env`` the program is started through ``env``,
    which adds the variable to the inherited environment), ``answers`` an AnswersStore (else a file at ``answers_path``, else in memory), ``classifier`` the caller's fast-tier model call."""
    REQUIRES = ()     # standard library; ESOI is a program the command starts

    def __init__(self, command: Sequence[str] = ("python3", "-m", "esoi"), pythonpath: str = "", folder: str = "", timeout: int = 60, runner: Optional[Runner] = None,
                 base_env: Optional[Mapping[str, str]] = None, answers: Optional[AnswersStore] = None, answers_path: str = "", classifier: Optional[Classifier] = None,
                 finder: Any = None, may_decide: bool = False, judging: Any = None) -> None:
        self.command, self.pythonpath, self.folder, self.timeout = tuple(command), pythonpath, folder, int(timeout)
        self.runner, self.base_env, self.classifier, self.finder = runner or subprocess_runner, base_env, classifier, finder
        self.judging = judging      # FocusJudging: what AI thinks of and compares; the hub's arm when none is given
        self.may_decide = bool(may_decide)      # the caller's own access rule says who may decide; an intent's owner only says whose perspective it is
        self.answers: AnswersStore = answers or (FileAnswers(answers_path) if answers_path else MemoryAnswers())

    def run(self, args: Sequence[str], as_ai: bool = False) -> Any:
        """One ESOI call. ``as_ai``: a call made by the program itself, not the carrying out of a button a person pressed. The mark goes into the environment of the program that is started; a
        caller's own runner that is given neither ``base_env`` nor ``pythonpath`` gets the call as it is, and marks what it starts itself."""
        argv = list(self.command) + (["--config", self.folder] if self.folder else []) + list(args)
        env = self.base_env
        added = [("PYTHONPATH", self.pythonpath)] if self.pythonpath else []
        added += [AS_AI] if as_ai and (added or env is not None or self.runner is subprocess_runner) else []
        if added and env is not None:
            env = dict(env)
            for name, value in added:
                env[name] = value + (os.pathsep + env[name] if name == "PYTHONPATH" and env.get(name) else "")
        elif added:
            argv = ["env", *(f"{name}={value}" for name, value in added)] + argv
        return self.runner(argv, env, self.timeout)

    def json(self, args: Sequence[str], as_ai: bool = False) -> Any:
        """Parsed JSON of a call, or an ``{"error": text}`` object."""
        done = self.run(args, as_ai)
        if done.returncode != 0:
            return {"error": plain(done.stderr or done.stdout) or f"esoi stopped with status {done.returncode}"}
        try:
            return json.loads(done.stdout)
        except ValueError:
            return {"error": "esoi did not return JSON"}

    def offer(self, person: str, focus: str = "") -> Dict[str, Any]:
        """The open asks of one person: ``{"ok": True, "asks": [...]}`` or ``{"ok": False, "error": plain text, "asks": []}``. Every line that is ready to be carried out is its own ask, with its
        holder and how. A line handed over that is AI's or an automation's is not among the asks:
        it is under ``handed``, for the caller to have done, and so is what AI has to think over (``takes`` "work", see ``work``). What is somebody else's turn is under ``waiting``: shown, not
        asked. Never raises."""
        if not valid_person(person):
            return {"ok": False, "error": "No person key was supplied, so nothing was asked of ESOI.", "asks": []}
        payload = self.json(["next", "--json", "--person", person] + (["--focus", focus] if focus else []), as_ai=True)
        problem = check_next(payload)
        if problem:
            return {"ok": False, "error": plain(problem), "asks": []}
        act = payload.get("act")
        if act and self.may_decide and act.get("how") == "wait" and act.get("kind") in ("keep-applied", "choose-option") and (act.get("holder") or {}).get("type") == "human":
            act = whole_screen(self, person, act)      # ESOI only says who is waited for, and the caller says this person may answer
        asks = asks_of(act, self.may_decide) if act else []
        handed = [a for a in asks if for_a_machine(a)]
        waiting = [a for a in asks if a.get("waiting") and not for_a_machine(a)]
        out = {"ok": True, "asks": [a for a in asks if not for_a_machine(a) and not a.get("waiting")], "contract": CONTRACT_VERSION}
        return {**out, **({"handed": handed} if handed else {}), **({"waiting": waiting} if waiting else {})}

    def answer(self, person: str, ask_id: str, choice_id: str) -> Dict[str, Any]:
        """What a button does. ``person`` is the authenticated person's key from the caller; it is never read from the act or from request text. Never raises."""
        if not valid_person(person):
            return refuse("No person key was supplied, so nothing was applied.")
        if choice_id == DIFFERENT_TOPIC:
            return {"ok": True, "status": DIFFERENT_TOPIC, "message": "Understood, that is a different topic. Nothing was changed."}
        if not isinstance(ask_id, str) or not ask_id or not isinstance(choice_id, str) or not choice_id:
            return refuse("An ask id and a choice id are both needed.")
        with LOCK:
            done = self.answers.read().get(ask_id)
            if isinstance(done, dict):
                if done.get("status") == "running":
                    return refuse("That answer is already being applied.", ask_id=ask_id)
                return {**done, "repeat": True}
            listed = self.json(["pending", "--json", "--person", person])
            problem = check_pending(listed)
            if problem:
                return refuse(problem, ask_id=ask_id)
            entry = next((r for r in listed if r["id"] == ask_id and r.get("status") in ("open", "deferred")), None)
            if entry is None:
                return refuse("That question is no longer open, so the answer was not applied. Ask again to see what is open now.", ask_id=ask_id)
            act = entry["act"]
            if act.get("kind") in WORD_KINDS:
                return refuse("This one is answered in your own words, not with a button, so nothing was applied.", ask_id=ask_id)
            picked = next((c for c in choices_of(act) if c["id"] == choice_id), None)
            if picked is None:
                return refuse("That is not one of the choices of this question.", ask_id=ask_id)
            if act.get("kind") == "choose-intent":
                return {"ok": True, "status": "focus", "focus": choice_id, "ask_id": ask_id, "message": "Focus chosen. Ask for the next question with this focus."}
            owners = [str(o) for o in act.get("owners") or []]
            if picked["owner_only"] and person not in owners and not self.may_decide:
                return refuse("That choice is the owner's to make" + (f": {', '.join(owners)}." if owners else "."), ask_id=ask_id)
            plan = ["reply", "--person", person, "--act", ask_id, "--choice", choice_id, "--apply"]
            close = None
            if picked["command"] and act.get("kind") != "place-intent":
                built = rebuild(picked["command"], person)
                if built.get("error"):
                    return refuse(built["error"], ask_id=ask_id)
                plan, close = built["args"], ["reply", "--person", person, "--act", ask_id, "--choice", choice_id, "--apply"]
            book = dict(self.answers.read())
            book[ask_id] = {"status": "running", "person": person}
            self.answers.write(book)
            ran = self.run(plan)
            closed = self.run(close) if close and ran.returncode == 0 else None
            book = dict(self.answers.read())
            if ran.returncode != 0:
                book.pop(ask_id, None)
                self.answers.write(book)
                return refuse(ran.stderr or ran.stdout or "ESOI did not apply that answer.", ask_id=ask_id)
            result = {"ok": True, "status": "applied", "ask_id": ask_id, "choice_id": choice_id, "person": person,
                      "message": plain(ran.stdout) or "Applied.", "closed": None if closed is None else closed.returncode == 0}
            book[ask_id] = result
            self.answers.write(book)
            return result

    def reply_in_words(self, person: str, words: str, ask: Callable[[str], str], intent: str = "", new: bool = False, reply_to: str = "") -> Dict[str, Any]:
        """Take what a person said, in any words, as answers: everything open of an intent, or the screen they were shown. ``ask`` is the caller's model call (prompt to text), ``intent`` the
        one meant (the ask's ``intent``; empty for the only one, or a first one) ``new`` says that these words begin another, and ``reply_to`` which ask or line they reply to (an ask id or an ``applied_id``;
        empty: the first one open). See ``take_reply``. Never raises."""
        if not valid_person(person):
            return refuse("No person key was supplied, so nothing was applied.")
        if not str(words or "").strip():
            return refuse("There are no words to read, so nothing was applied.")
        with LOCK:
            try:
                return take_reply(self, person, str(words).strip(), ask, intent, new, reply_to)
            except Exception as error:  # noqa: BLE001 -- the promise of this call is a plain result, never a traceback
                return refuse(f"The reply could not be taken in, so nothing more was applied ({type(error).__name__}: {error}).")

    def work(self, person: str, ask: Callable[[str], str], intent: str = "") -> Dict[str, Any]:
        """Do what is AI's before anything more is asked of anyone, then offer what comes next: ``offer`` with ``done`` (the kinds worked). A choice that was handed to AI and falls outside
        its limits comes back as an ask of the owner. Never raises."""
        if not valid_person(person):
            return {"ok": False, "error": "No person key was supplied, so nothing was asked of ESOI.", "asks": []}
        with LOCK:
            try:
                return offered_after(self, person, work(self, person, ask, intent), intent)
            except Exception as error:  # noqa: BLE001 -- the promise of this call is a plain result, never a traceback
                return {"ok": False, "error": plain(f"{type(error).__name__}: {error}"), "asks": []}

    def route(self, text: str = "", *, choice_id: str = "", ask_id: str = "", focus: str = "", open_asks: Sequence[Mapping[str, Any]] = (),
              focus_candidates: Sequence[Mapping[str, str]] = ()) -> Dict[str, Any]:
        return route_reply(text, choice_id=choice_id, ask_id=ask_id, focus=focus, open_asks=open_asks, focus_candidates=focus_candidates, classifier=self.classifier)
