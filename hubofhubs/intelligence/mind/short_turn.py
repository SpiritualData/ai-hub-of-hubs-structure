"""The turns that take no plan: a message that asks for nothing, one answered by reading, and one whose work lives where the assistant cannot reach.

The steps of Plan and respond to a request that come before planning. The path of the request (``request_router``) and the choice of reads (``choose_reads``) start together
(``start``); ``take`` then answers the turn, hands its work over, or returns None for the full flow, which keeps what was read. The system the hub is plugged into
(``TurnSystem``) supplies its own reads, what a person may see, its data, its voice and its hand-over. Structured verdicts only, never the words of a message."""
import contextvars
import logging
import time
from concurrent.futures import TimeoutError as FuturesTimeoutError
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Mapping, Optional, Protocol, Tuple

from hubofhubs.intelligence.mind.response_writer.out_of_reach import say_out_of_reach
from hubofhubs.intelligence.mind.response_writer.short_reply import ACCOUNT_READ, ASK_FIRST, DECLINE, NO_ACTION, acknowledge, answer_from_material, form_asked_for, short_path_of
from hubofhubs.intelligence.subconscious.focus_context.choose_reads import IF_SO, choose_reads
from hubofhubs.world.model_plumbing.model import STEP_SELECT, answer_with_reasoning
from hubofhubs.world.model_plumbing.scope import ScopedThreadPoolExecutor

log = logging.getLogger("hubofhubs.short_turn")

ENVIRONMENT_PATH = "external_environment"
OUT_OF_REACH = "out_of_reach"
HANDED_OVER = "handed_over"
LACKS = "lacks"      # the read choice: nothing can be done until the person gives something
#: A kind of answer the read choice names -> the judged paths it contradicts.
OVERRIDDEN = {LACKS: ("direct_reply", ACCOUNT_READ), IF_SO: ("quick_operation",)}
WEB_SEARCH_READ = "web"
WEB_PAGE_READ = "web_page"
SEARCH_READ = "search"
#: Characters of one read shown to the writer. A web page is read further (a pasted link is read as a whole), as is a read the system marked ``records_added``.
READ_CHARS = 8000
PAGE_CHARS = 30000
SUMMARY_CHARS = 200
CONTEXT_TAIL_CHARS = 250
#: Characters of the conversation that go with handed-over work.
WORK_CONVERSATION_CHARS = 1500
CHOICE_SYSTEM = "Answer exactly what is asked and nothing else. Never use em dashes."
#: A text in the person's name follows how they said they write, wherever they said it: searched for beside the chosen reads.
VOICE_SEARCH = "brand voice notes, writing preferences, words to avoid and sign-off for messages"
MISSING_PROMPT = "{message}\n\nWhat was read so far did not hold this, which the answer needs: {missing}"
#: Why it is out of reach and what works now; the system adds how such a computer is connected.
OUT_OF_REACH_FACTS = """WHY IT IS OUT OF REACH: this chat cannot open or change anything on a computer or service that is not connected to their account, and no connected computer covers this.
WHAT THEY CAN DO NOW: attach the file to a message in this chat, or paste its text or numbers here."""
SEARCH_LINE = f"- {SEARCH_READ}(text): search the person's own notes and documents by meaning"
OPERATIONS_LINE = "- Operations on their records, each called by its own name: {operations}"
WEB_LINES = (f"- {WEB_SEARCH_READ}(text, fresh): search the public web; fresh true for a figure that changes (a price, a rate, a date of a coming event)",
             f"- {WEB_PAGE_READ}(url, focus, full): open one web page; full true for a link the person sent, otherwise focus says what to find on it")
#: What waits on a message, so the full flow reads it. ``matched_operation`` (one that matched and did not take the turn) holds back only a turn that asks for nothing:
#: on a turn that reads, the read choice has already said nothing is to be done.
WAITING_NAMES = {"attachments": "an attachment", "held_brainstorm": "a held brainstorm", "plan_set": "a plan already set", "matched_operation": "a matched operation",
                 "awaiting_value": "an operation waiting for a value", "open_confirm": "a confirm that is open", "caller_read": "material the caller read",
                 "open_offer": "an open offer"}

Entry = Dict[str, Any]
Runner = Callable[[Dict[str, Any]], Optional[Entry]]


@dataclass
class OwnRead:
    """A read the system offers beside the general ones. ``line``: its catalogue line, ``name(args): what it answers``. ``run`` checks that the asker may see what the
    arguments name: the model chose them."""
    name: str
    line: str
    run: Runner


@dataclass
class HandOver:
    """What the system's queue said. ``receipt``: it confirmed the work. ``parked``: it asked for approval instead (``decision_id``). Neither: it refused."""
    receipt: str = ""
    parked: str = ""
    decision_id: Optional[str] = None


@dataclass
class Turn:
    """One request. ``message``: as it arrived; ``own``: the person's words in it; ``before``: what came before them. ``gathered`` is added to, so the full flow keeps
    every read made here; ``private`` receives what the reply's sentences must not repeat; ``asks`` is the kind of judgment the read choice names, set before any read is made."""
    message: str
    own: str
    before: str
    conversation: str
    context_view: str
    today: str
    shared: bool = False
    gathered: List[Entry] = field(default_factory=list)
    private: Any = None
    asks: str = ""


@dataclass
class ShortReply:
    text: str
    exit_reason: str
    rationale: str
    intent: str
    model: Optional[str] = None
    decision_id: Optional[str] = None
    from_reads: bool = False


class TurnSystem(Protocol):
    """What the system plugs into these turns."""

    def start_ahead(self, call: Callable[[], Any]) -> Any: ...            # a future; its cost counts on the turn only when collected

    def collect(self, future: Any) -> Any: ...

    def status(self, text: str) -> None: ...

    def chooser(self) -> Tuple[Any, Optional[str]]: ...                    # (provider, model) of the read choice

    def writer(self) -> Tuple[Any, Optional[str]]: ...

    def voice(self) -> str: ...

    def held_facts(self) -> List[str]: ...                                 # lines on what the turn holds and does not hold

    def own_reads(self) -> List[OwnRead]: ...

    def record_operations(self) -> List[str]: ...

    def run_record_operation(self, name: str, args: Dict[str, Any]) -> Optional[Entry]: ...   # None when ``name`` is no read of theirs

    def search(self) -> Optional[Callable[[str], Entry]]: ...

    def web(self) -> Optional[Callable[[Dict[str, Any]], Entry]]: ...

    def tools(self) -> List[Any]: ...                                      # tool specs; only those that change nothing are offered

    def run_tool(self, name: str, args: Dict[str, Any]) -> Entry: ...

    def read_timeout(self) -> float: ...

    def guidance(self) -> str: ...

    def shared_cards(self) -> Tuple[str, Any]: ...                         # (cards every reader may see, the private ones); raises when they cannot be told apart

    def shared_rule(self) -> str: ...

    def changes_offered(self) -> str: ...

    def material(self, view: str, gathered: List[Entry]) -> str: ...

    def waiting(self) -> Mapping[str, Any]: ...                            # by the names of ``WAITING_NAMES``

    def reach(self) -> Optional[Mapping[str, Any]]: ...                    # ``reach``, ``covered_by``, ``asks_change``, ``needs_records``, ``asks_own_updates``

    def connect_hint(self) -> str: ...

    def can_hand_over(self) -> bool: ...

    def goal_to_hand_over(self) -> Optional[str]: ...                      # None when the full flow must carry it (it leans on context, or records are to be kept)

    def hand_over(self, goal: str, brief: str) -> Optional[HandOver]: ...

    def say_queued(self, receipt: str) -> Tuple[str, Optional[str]]: ...   # (reply, model)


class ShortTurn:
    """One request's short turns: ``start`` beside the turn's other opening judgments, ``take`` before anything is planned."""

    def __init__(self, system: TurnSystem, turn: Turn, enabled: bool = True):
        self.system, self.turn, self.enabled = system, turn, enabled
        self.path_ahead = self.reads_ahead = self.guidance_ahead = self.form_ahead = None
        self.choose: Optional[Callable[..., Any]] = None
        self.chosen: Any = None
        self.weighed = False      # ``chosen`` is settled for this turn
        self.check: Optional[Callable[[str], str]] = None
        self.runners: Dict[str, Runner] = {}

    # --- started ----------------------------------------------------------------

    def start(self, route: Optional[Callable[[str, Mapping[str, Any]], Any]], read: bool = True) -> None:
        """Start the path judgment and, where a short turn may be taken (``read``), the read choice and the guidance search beside it."""
        if route is None:
            return
        context = {"before": self.turn.before[-CONTEXT_TAIL_CHARS:]}
        self.path_ahead = self.system.start_ahead(lambda: route(self.turn.own, context))
        if not self.enabled or not read:
            return
        catalogue, self.runners = self.catalogue()
        held, message, conversation = self.held_context(), self.turn.own, self.turn.before
        provider, model = self.system.chooser()

        def ask(prompt: str) -> str:
            return str(answer_with_reasoning(provider, [{"role": "user", "content": prompt}], model=model, step=STEP_SELECT, system=CHOICE_SYSTEM) or "")

        def choose(missing: str = "") -> Any:
            return choose_reads(ask, MISSING_PROMPT.format(message=message, missing=missing) if missing else message, catalogue, context=held, conversation=conversation)

        self.guidance_ahead = self.system.start_ahead(self.system.guidance)
        self.reads_ahead = self.system.start_ahead(choose)
        if conversation.strip():
            self.form_ahead = self.system.start_ahead(lambda: form_asked_for(ask, message=message, conversation=conversation))
        self.choose, self.check = choose, ask

    def held_context(self) -> str:
        facts = "\n".join([f"Today: {self.turn.today}", *self.system.held_facts()])
        return f"{facts}\n{str(self.turn.context_view or '').split('## Discovery')[0].strip()}"

    def catalogue(self) -> Tuple[str, Dict[str, Runner]]:
        """``(text, runners)``: one line per read this turn may make, and the function that makes each. The system's own reads come first: each answers what several
        lists would."""
        lines: List[str] = []
        runners: Dict[str, Runner] = {}
        for own in self.system.own_reads():
            lines.append(f"- {own.line}")
            runners[own.name] = own.run
        search = self.system.search()
        if search is not None:
            lines.append(SEARCH_LINE)
            runners[SEARCH_READ] = lambda args: search(str(args.get("text") or self.turn.message))
        lines += [OPERATIONS_LINE.format(operations=text) for text in self.system.record_operations()]
        web = self.system.web()
        if web is not None:
            lines += WEB_LINES
            runners[WEB_SEARCH_READ] = lambda args: web({"web": str(args.get("text") or self.turn.own), "fresh": bool(args.get("fresh"))})
            runners[WEB_PAGE_READ] = lambda args: web({"web_page": str(args.get("url") or ""), "focus": args.get("focus"), "full": bool(args.get("full"))})
        for spec in sorted(self.system.tools(), key=lambda s: s.name):
            if spec.mutates or spec.flow_owned:
                continue
            summary = " ".join(spec.full_description("").strip().split("\n\n")[0].split())[:SUMMARY_CHARS]
            lines.append(f"- {spec.name}({', '.join(spec.public_parameters().get('properties') or {})}): {summary}")
            runners[spec.name] = lambda args, name=spec.name: self.system.run_tool(name, args)
        return "\n".join(lines), runners

    # --- what the judgments say ---------------------------------------------------

    def form_asked(self) -> str:
        """Their own words, said earlier in the conversation, on how replies are to be; "" when there are none or it could not be read."""
        if self.form_ahead is None:
            return ""
        try:
            return str(self.system.collect(self.form_ahead) or "")
        except Exception:  # noqa: BLE001 -- the writer still reads the conversation itself
            log.warning("the asked form was not read", exc_info=True)
            return ""

    def path(self) -> Optional[Mapping[str, Any]]:
        """The judged path (``{"path", ...}``), or None when none was judged."""
        if self.path_ahead is None:
            return None
        try:
            return self.system.collect(self.path_ahead) or None
        except Exception:  # noqa: BLE001 -- routing only informs; the planner decides when it cannot
            log.warning("route by path skipped", exc_info=True)
            return None

    def reads_chosen(self) -> Any:
        """The read choice. One that overrides the path judged apart from it (a question back where that found a reply to write, a condition where it found an order) is made
        a second time, and holds only when it is made again."""
        if self.reads_ahead is None or self.weighed:
            return self.chosen
        self.weighed = True
        try:
            self.chosen = self.system.collect(self.reads_ahead)
            if self.chosen is not None and self.choose is not None and (self.path() or {}).get("path") in OVERRIDDEN.get(self.chosen.asks, ()):
                again = self.choose()
                log.info("short turn: read choice %s made again: %s", self.chosen.asks, again.asks if again is not None else None)
                self.chosen = again or self.chosen
        except Exception:  # noqa: BLE001 -- no choice of reads leaves the turn to the full flow
            log.warning("reads not chosen", exc_info=True)
        return self.chosen

    def path_says_reply(self) -> bool:
        """The judged path already says the reply is a refusal or a question."""
        return self.enabled and (self.path() or {}).get("path") in (DECLINE, ASK_FIRST)

    def only_telling_asked(self, awaiting_value: Any = None) -> bool:
        """Two judgments made apart agree that the turn only tells: the path is ``direct_reply``, or ``account_read`` with its reads chosen, and the
        read choice found nothing to change; or the read choice names a text written in the reply ("put that as one shopping line"), which a path judged from the message
        alone takes for a change. Operations are then not asked about: a listing operation answers a question of judgment with its list, and costs a call more. An
        operation that waits for a value is always asked about."""
        if not self.enabled or awaiting_value or self.reads_ahead is None:
            return False
        path = (self.path() or {}).get("path")
        chosen = self.reads_chosen()
        if chosen is None:
            return False
        if chosen.asks == IF_SO and chosen.reads:
            return True
        if path not in ("direct_reply", ACCOUNT_READ):
            return path == "quick_operation" and chosen.only_reads is True and chosen.asks == "text"
        return chosen.tells(path) and (path == "direct_reply" or bool(chosen.reads))

    def reading_serves(self) -> bool:
        """The read choice named reads that answer the message."""
        chosen = self.reads_chosen()
        return bool(chosen is not None and chosen.only_reads and chosen.reads)

    def waiting_on(self, path: str) -> str:
        waiting = self.system.waiting()
        return ", ".join(said for name, said in WAITING_NAMES.items() if waiting.get(name) and (name != "matched_operation" or path == NO_ACTION)
                         and (name != "caller_read" or path != ASK_FIRST))      # a question back needs none of what the caller read

    # --- reads --------------------------------------------------------------------

    def make_read(self, read: Entry) -> Optional[Entry]:
        """One chosen read. A name that is not a read of this turn is dropped, never guessed at."""
        name, args = read["name"].split("(")[0].strip(), read["args"]
        if name in self.runners:
            return self.runners[name](args)
        found = self.system.run_record_operation(name, args)
        if found is None:
            log.info("short turn: %s is not a read of this turn", name)
        return found

    def make_reads(self, reads: List[Entry], others: List[Callable[[], Any]]) -> Tuple[List[Entry], List[Any]]:
        """The chosen reads (and ``others``) at the same time; ``(gathered, others' results)``."""
        calls = [lambda read=read: self.make_read(read) for read in reads] + list(others)
        if not calls:
            return [], []
        timeout = self.system.read_timeout()
        pool = ScopedThreadPoolExecutor(max_workers=len(calls))
        try:
            # Each read runs in a copy of this thread's context: who may read the reply travels with it.
            futures = [pool.submit(contextvars.copy_context().run, call) for call in calls]
            results: List[Any] = []
            for future in futures:
                try:
                    results.append(future.result(timeout=timeout))
                except FuturesTimeoutError:
                    results.append({"kind": "error", "error": f"a read timed out after {timeout:.0f}s"})
                except Exception as error:  # noqa: BLE001 -- a read that fails is reported as unread
                    log.warning("short turn read failed", exc_info=True)
                    results.append({"kind": "error", "error": type(error).__name__})
        finally:
            pool.shutdown(wait=False)
        gathered = []
        for entry in results[:len(reads)]:
            if entry:
                # A read the system added records to is bounded by its own parts.
                limit = PAGE_CHARS if str(entry.get("locator") or "").startswith("http") or entry.get("records_added") else READ_CHARS
                if len(str(entry.get("text") or "")) > limit:
                    entry = dict(entry, text=str(entry["text"])[:limit] + "\n(cut: more was read than is shown)")
                gathered.append(entry)
        return gathered, results[len(reads):]

    # --- the turn -----------------------------------------------------------------

    def take(self) -> Optional[ShortReply]:
        """The reply of a turn that needs no plan, or None for the full flow (which keeps whatever was read)."""
        judged = (self.path() or {}).get("path")
        if not self.enabled or not judged:
            return None
        return self.take_environment(judged) or self.take_short_path(judged)

    def take_environment(self, judged: str) -> Optional[ShortReply]:
        """Work that lives where the assistant cannot reach: covered and ordered, it is handed over; covered by nothing, it gets one writing call."""
        if judged != ENVIRONMENT_PATH or self.reading_serves():      # a pasted link is opened, or shown not to open, before anything is called out of reach
            return None
        verdict = self.system.reach()
        if not verdict or verdict.get("reach") != "outside" or verdict.get("needs_records") is True or verdict.get("asks_own_updates") is True:
            return None
        waiting = dict(self.system.waiting(), caller_read=False)      # guide sections the caller read neither open a computer nor do its work
        blocked = ", ".join(said for name, said in WAITING_NAMES.items() if waiting.get(name) and name != "matched_operation")
        if blocked:
            log.info("environment turn not taken: %s", blocked)
            return None
        if not verdict.get("covered_by"):
            return self.answer_out_of_reach()
        return self.hand_over() if verdict.get("asks_change") is True else None

    def answer_out_of_reach(self) -> Optional[ShortReply]:
        try:
            provider, model = self.system.writer()
            self.system.status("Answering")
            text = say_out_of_reach(provider, message=self.turn.own, facts=f"{OUT_OF_REACH_FACTS} {self.system.connect_hint()}".strip(), rules=self.system.voice(),
                                    model=model, conversation=self.turn.before)
        except Exception:  # noqa: BLE001 -- the full flow answers when this cannot
            log.warning("out-of-reach reply failed, planning normally", exc_info=True)
            return None
        return ShortReply(text, OUT_OF_REACH, "Nothing connected can reach it.", "ask", model) if text else None

    def hand_over(self) -> Optional[ShortReply]:
        """Queue the work and say so, once the queue confirmed. A refusal returns None; an approval the queue asked for is the reply."""
        goal = self.system.goal_to_hand_over() if self.system.can_hand_over() else None
        if not goal:
            return None
        # The brief is what the queued task reads as; the person's own words are put under it by the queue.
        before = self.turn.before
        brief = goal + (f"\n\nThe conversation before this:\n{before[-WORK_CONVERSATION_CHARS:]}" if before else "")
        started = time.monotonic()
        done = self.system.hand_over(goal, brief)
        if done is None:
            return None
        if done.parked:
            return ShortReply(done.parked, HANDED_OVER, "The queue asked for approval.", "act", decision_id=done.decision_id)
        if not done.receipt:
            log.info("environment turn: the queue did not confirm; the full flow takes the turn")
            return None
        log.info("environment turn: queued in %.1fs", time.monotonic() - started)
        text, model = self.system.say_queued(done.receipt)
        # The work is queued: the full flow must not take the turn and queue it again, so the queue's own receipt is said when nothing else was written.
        return ShortReply(text or done.receipt, HANDED_OVER, "Queued for a connected environment.", "act", model)

    def take_short_path(self, judged: str) -> Optional[ShortReply]:
        chosen = self.reads_chosen() if judged != NO_ACTION else None      # a decline or a question reads what was chosen for it, if anything
        self.turn.asks = chosen.asks if chosen is not None else ""
        path = short_path_of(judged, chosen.tells(judged) if chosen is not None else None, len(chosen.reads) if chosen is not None else 0)
        if chosen is not None and chosen.asks == LACKS and judged != ENVIRONMENT_PATH and not self.reading_serves():      # no operation took it either and no read supplies it: a question back, not a plan
            path = ASK_FIRST
        if not path and judged == "quick_operation" and self.system.waiting().get("operation_unsure"):      # filled, but not surely the one they mean: asked, not planned
            path = ASK_FIRST
        if judged == "web_search" and self.system.web() is None:
            path = ""
        # A link or a stored document can be judged as work on a machine; when the read choice named reads that are all it takes, it is a read.
        if judged == ENVIRONMENT_PATH and self.reading_serves():
            path = ACCOUNT_READ
        if not path:
            log.info("short turn not taken: path %s, only reads %s", judged, chosen.only_reads if chosen is not None else None)
            return None
        blocked = self.waiting_on(path)
        if blocked:
            log.info("short turn not taken: %s", blocked)
            return None
        try:
            provider, model = self.system.writer()
            if path == NO_ACTION:
                self.system.status("Answering")
                text = acknowledge(provider, message=self.turn.message, rules=self.system.voice(), model=model, conversation=self.turn.conversation)
            else:
                text = self.answer_from_reads(provider, model, path, chosen, unclear=judged == ASK_FIRST)
        except Exception:  # noqa: BLE001 -- the full flow answers when the short one cannot
            log.warning("short turn failed, planning normally", exc_info=True)
            return None
        if not text:
            return None
        log.info("short turn: %s reply written", path)
        nothing = path == NO_ACTION
        return ShortReply(text, path, "A message that asks for nothing." if nothing else "Answered by reading what it needs.", "inform" if nothing else "ask", model,
                          from_reads=True)

    def answer_from_reads(self, provider: Any, model: Optional[str], path: str, chosen: Any, unclear: bool = False) -> str:
        """The reads, then one writing call. What the writer says is missing is read once more before the full flow is given the turn; ``unclear`` (the path judgment found
        the message to lack something only the person can say): it is asked for instead."""
        turn, short = self.turn, path in (DECLINE, ASK_FIRST)      # a decline or a question makes the reads chosen for it, but no guidance is searched for it
        reads = list(chosen.reads) if chosen is not None else []
        asks = turn.asks
        if asks == "text" and SEARCH_READ in self.runners:
            reads.append({"name": SEARCH_READ, "args": {"text": VOICE_SEARCH}})
        names = {read["name"].split("(")[0].strip() for read in reads}
        self.system.status("Searching the web…" if WEB_SEARCH_READ in names else "Reading a web page…" if WEB_PAGE_READ in names
                           else "Reading your records…" if reads else "Answering")
        started = time.monotonic()
        others: List[Callable[[], Any]] = [lambda: "" if short else self.guidance()]
        if turn.shared:
            others.append(self.system.shared_cards)
        gathered, results = self.make_reads(reads, others)
        log.info("short turn %s: %d read(s) %s and the guidance in %.1fs", path, len(reads), [read["name"] for read in reads], time.monotonic() - started)
        turn.gathered.extend(gathered)
        guidance = results[0] if results and isinstance(results[0], str) else ""
        cards = ""
        if turn.shared:
            if not isinstance(results[1], tuple):
                log.info("short turn not taken: the shared thread's private cards could not be told apart")
                return ""
            cards, turn.private = results[1]      # the reply's sentences are also held to these when the turn finishes
        view = "\n\n".join(p for p in (guidance, cards, turn.context_view, self.system.shared_rule() if turn.shared else "") if p)
        offered = self.system.changes_offered() if short else ""      # a question or a refusal offers only what can be done here
        self.system.status("Answering")

        def write(all_read: bool = False, path: str = path) -> Any:
            return answer_from_material(provider, message=turn.message, material=self.system.material(view, turn.gathered),
                                        rules="\n\n".join(p for p in (self.system.voice(), offered) if p), model=model, today=turn.today,
                                        conversation=turn.conversation, path=path, asks=asks, all_read=all_read, check=self.check,
                                        opened=any(entry.get("lead") for entry in turn.gathered), open_word=str((self.path() or {}).get("open") or "") if path == ASK_FIRST else "",
                                        may_change=chosen is not None and not chosen.only_told, asked_form=asked_form)

        asked_form = self.form_asked() if not short else ""
        answer = write()
        if answer.to_change:
            log.info("short turn: something is to be changed (%s); the full flow takes the turn with the reads kept", answer.to_change)
            return ""
        if not answer.enough and unclear and not short:
            short, answer = True, write(path=ASK_FIRST)
        if not answer.enough and not short:
            more = self.missing_reads(answer.missing, made=reads)
            if more is not None:
                found, _ = self.make_reads(more, [])
                log.info("short turn: read %s for what was missing (%s)", [read["name"] for read in more], answer.missing)
                gathered += found
                turn.gathered.extend(found)
                answer = write(all_read=True)
        if not answer.enough:
            log.info("short turn: the material did not answer (%s); the full flow takes the turn with the reads kept", answer.missing)
            return ""
        # Counts of open goals are no opening to someone who is upset, nor to a refusal or a question back.
        leads = [] if short or asks in ("upset", "unsafe") else [str(entry.get("lead") or "").strip() for entry in gathered]      # a read's lead sentence: the writer was told it is already said
        return "\n\n".join(p for p in [*leads, answer.text] if p) if answer.text else ""

    def missing_reads(self, missing: str, made: List[Entry]) -> Optional[List[Entry]]:
        """The reads that could hold what is missing, once a turn and never one already made. [] says that nothing more can be read, so the writer answers from what there
        is; None leaves the turn to the full flow (a change the person asked for is no read)."""
        if self.choose is None or not missing:
            return None
        chosen = self.choose(missing)
        if chosen is None or not chosen.only_reads:
            return None
        more = [read for read in chosen.reads if read not in made]
        if not more and SEARCH_READ in self.runners and all(read["name"] != SEARCH_READ for read in made):      # nothing of theirs is told as not recorded before their records were searched for it
            more = [{"name": SEARCH_READ, "args": {"text": self.turn.own}}]
        return more

    def guidance(self) -> str:
        """The guidance searched for ahead, or searched for now when that was not started or failed."""
        if self.guidance_ahead is not None:
            try:
                return self.system.collect(self.guidance_ahead)
            except Exception:  # noqa: BLE001 -- searched for again below, where a failure is seen
                log.debug("guidance not searched ahead", exc_info=True)
        return self.system.guidance()
