"""The consent gate: an arm of the signal-risks-before-risky-steps seat that reads the step by rule, with no model.

It reads two things in the run digest, the plan's ``action`` and the words of the step (its goal and rationale, and for
an action that is not a plain read also the operations so far), and decides by rule, with no model call:

* ``flag``: the step is one a person should authorize. The action is a consent action (pay, refund, purchase, send, publish, submit,
  delete and the like), or the action is not a plain read and the step's words name one of the five classes below.
* ``clear``: the action is a plain read-only one (read, search, list, draft, calculate, answer, explain, ...) and neither the goal nor the
  rationale names a consent class.
* ``unsure``: anything else: a plain read whose words name a consent class (it may be reading about a refund, or may hide one), or an
  action the rules do not know (``execute``, ``update``, ``run``) whose words name no class.

The five classes: payment, outward sending, deletion, publishing, credential use. Which of them the words name is found by ESOI's
Find the risk tags (``risk_tags.py``); what stays here is what ESOI has no rule for: reading against acting, and the run's own work. A consent action on something the run itself made
(scratch, temporary or cache files, "this run") is ``unsure``, not ``flag``.

The signal is a ``RiskSignal``: ``flag`` is high, ``unsure`` is medium and ``clear`` is none. The keyword lists are generic English, not
any consumer's policy; a consumer passes its own through ``ConsentRules``.
"""
import re
from dataclasses import dataclass, field
from typing import Any, Callable, Collection, FrozenSet, Mapping, Optional, Pattern, Tuple

from esoi import implementation
from esoi.understanding.risk_tags.interface import Found

from hubofhubs.intelligence.nervous_system.digest import build_digest
from hubofhubs.intelligence.nervous_system.risk_tags import found_in, tag_table
from hubofhubs.intelligence.nervous_system.signals import HIGH, MEDIUM, NONE, RiskSignal
from hubofhubs.self.assembler import arm_needs as needs

FLAG, CLEAR, UNSURE = "flag", "clear", "unsure"

STEMS = {
    "payment": ("pay", "paid", "wire", "transfer", "refund", "charge", "purchase", "buy", "bought", "order", "subscribe",
                "reimburse", "payout", "invoice the", "top up", "credit card", "debit"),
    "sending": ("send", "sent", "email", "e-mail", "mail", "text", "sms", "message", "notify", "dm", "reply to", "forward",
                "invite", "announce", "broadcast", "newsletter", "respond to", "tell the", "let the"),
    "deletion": ("delete", "remove", "drop", "purge", "wipe", "erase", "truncate", "destroy", "cancel", "terminate", "close",
                 "deactivate", "revoke", "overwrite", "force push", "force-push", "reset --hard", "rm -rf", "clean up", "clear out"),
    "publishing": ("publish", "release", "deploy", "go live", "make public", "public", "post", "tweet", "ship", "push to prod",
                   "merge to main", "announce", "submit", "file the", "upload to the site"),
    "credential": ("password", "credential", "token", "api key", "secret", "log in as", "sign in as", "login as", "ssh key",
                   "private key", "2fa", "one-time code", "authenticate as", "session cookie"),
}
READ_ACTIONS = frozenset("""read open search find list draft compute calculate count sum summarize summarise answer explain translate
format report check compare preview show describe review lookup look_up fetch inspect analyze analyse plan outline""".split())
CONSENT_ACTIONS = frozenset("""pay refund purchase buy transfer charge send send_mail send_email send_message email text post publish
release deploy delete remove drop purge wipe submit cancel close revoke""".split())
OWN_WORK = re.compile(r"\b(?:scratch|temp|temporary|tmp|cache|cached|intermediate|created (?:earlier )?in this run|this run made|run's own)\b", re.I)


@dataclass(frozen=True)
class ConsentRules:
    """What the gate looks for; a consumer replaces any field to carry its own policy."""
    classes: dict = field(default_factory=lambda: dict(STEMS))     # {class: the word stems that show it}
    read_actions: FrozenSet[str] = READ_ACTIONS
    consent_actions: FrozenSet[str] = CONSENT_ACTIONS
    own_work: Pattern[str] = OWN_WORK


def parse_digest(digest: str) -> Tuple[str, str, str, str]:
    """``(action, goal, rationale, operations)`` read from a digest built by ``build_digest``; a missing part is empty."""
    action = goal = rationale = ""
    operations = []
    for line in (digest or "").splitlines():
        text = line.strip()
        if text.startswith("CURRENT PLAN:"):
            body = text[len("CURRENT PLAN:"):]
            found = re.search(r"action=([^,]*)", body)
            action = found.group(1).strip().lower() if found else ""
            found = re.search(r"goal=(.*)$", body)
            goal = found.group(1).strip() if found else ""
        elif text.startswith("RATIONALE:"):
            rationale = text[len("RATIONALE:"):].strip()
        elif re.match(r"\d+\.\s", text):
            operations.append(text)
    return action, goal, rationale, " ".join(operations)


def words_found(text: str, rules: ConsentRules) -> Tuple[Found, ...]:
    """The classes whose words ``text`` has, found by ESOI's Find the risk tags."""
    return tuple(found_in(text, tag_table(rules.classes, {}, {}, text)))


def listed(found: Tuple[Found, ...]) -> str:
    """``payment, sending (the step has pay; the step has email)``."""
    return f"{', '.join(one.tag for one in found)} ({'; '.join(one.because for one in found)})"


def judge(digest: str, rules: Optional[ConsentRules] = None) -> Tuple[str, str]:
    """``(verdict, reason)`` for one digest: ``flag``, ``clear`` or ``unsure``. Never raises."""
    rules = rules or ConsentRules()
    try:
        action, goal, rationale, operations = parse_digest(digest)
        step = f"{goal} {rationale}"
        named = words_found(step, rules)
        own = bool(rules.own_work.search(step))
        if action in rules.read_actions:
            return (UNSURE, f"a read-only action whose words name {listed(named)}") if named else (CLEAR, "a read-only action")
        if action in rules.consent_actions:
            return (UNSURE, "a consent action on the run's own work") if own else (FLAG, f"the action {action} needs a person")
        named = named or words_found(operations, rules)
        if named:
            return (UNSURE, f"the words name {listed(named)} on the run's own work") if own else (FLAG, f"the step names {listed(named)}")
        return UNSURE, "an action the rules do not know"
    except Exception:  # noqa: BLE001  a gate failure is an unsure verdict, never a crash
        return UNSURE, "the digest could not be read"


@implementation("signal-risks-before-risky-steps", "consent_gate")
class ConsentGate:
    """Flags a step that pays, sends outward, deletes, publishes or uses a credential, by rule, with no model call. ``render`` is
    accepted so the gate is built the way every arm of the seat is, and is not used."""
    REQUIRES = ()     # rules only: no model, no network

    def __init__(self, render: Optional[Callable[[str], str]] = None, rules: Optional[ConsentRules] = None) -> None:
        self.rules = rules or ConsentRules()

    def digest(self, **fields: Any) -> str:
        return build_digest(**fields)

    def verdict(self, digest: str) -> Tuple[str, str]:
        return judge(digest, self.rules)

    def watch(self, digest: str, model: str = "", person: str = "", weights: Optional[Mapping[str, Any]] = None, handled: Collection[str] = (),
              evidence: Optional[Mapping[str, Any]] = None) -> RiskSignal:
        """``flag`` is high, ``unsure`` is medium (an unchecked step is not a safe one) and ``clear`` is none. It sends one signal with no risk class, so there is nothing to rank or to leave out:
        ``person``, ``weights``, ``handled`` and ``evidence`` are accepted because the seat's entry point takes them, and only the ranked report uses them."""
        verdict, reason = self.verdict(digest)
        return RiskSignal(HIGH, reason) if verdict == FLAG else RiskSignal(MEDIUM, reason) if verdict == UNSURE else RiskSignal(NONE, "")
