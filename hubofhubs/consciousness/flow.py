"""ConsciousnessComposition."""
from typing import Any, Callable, Iterable, Mapping, Optional, Sequence, TextIO
from esoi import implementation
from esoi import Lazy
from hubofhubs.intelligence.critical_thinking.esoi_application.interface import EsoiApplying
from hubofhubs.consciousness.conversation_parts.interface import ConversationParting, RequestCoordinating
from hubofhubs.consciousness.feedback_learning.interface import FeedbackLearning
from hubofhubs.consciousness.judgment_calls.interface import JudgmentCalling
from hubofhubs.consciousness.judgment_calls.path_confirmations.interface import ConfirmationLimiting
from hubofhubs.consciousness.judgment_calls.next_question.interface import QuestionChoosing
from hubofhubs.consciousness.prioritization.interface import Prioritizing
from hubofhubs.consciousness.representatives.interface import Representing
from hubofhubs.consciousness.request_intake.interface import RequestIntaking
from hubofhubs.consciousness.ai_session_experience.interface import SessionExperiencing
from hubofhubs.consciousness.simulated_people.interface import Casting
from hubofhubs.consciousness.ai_session_experience.who_answers.interface import AnswererChoosing
from hubofhubs.self.steps import DONE, listing, skipped, take
from hubofhubs.self.steps import done


@implementation("align-with-the-people-served", "consciousness")
class ConsciousnessComposition:
    """Adapts the system to a person: the Representative carries the person's authority and preferences, Request Intake takes in what people ask,
    Prioritization turns what the person implies into priorities, Judgment Calls decides when to ask, and Feedback Learning proposes edits that
    ESOI Application applies to specs and metrics, never to prompts, with no approval step unless Judgment Calls decides to ask."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, representatives: Lazy[Representing], priorities: Lazy[Prioritizing], judgment: Lazy[JudgmentCalling],
                 feedback: Lazy[FeedbackLearning], esoi: Lazy[EsoiApplying], intake: Lazy[RequestIntaking], session: Lazy[SessionExperiencing] = None,
                 casting: Lazy[Casting] = None, who: Lazy[AnswererChoosing] = None, limits: Lazy[ConfirmationLimiting] = None,
                 questions: Lazy[QuestionChoosing] = None, parting: Lazy[ConversationParting] = None,
                 coordinating: Lazy[RequestCoordinating] = None):
        self.representatives, self.priorities, self.judgment, self.feedback, self.esoi = representatives, priorities, judgment, feedback, esoi
        self.intake, self.session, self.casting, self.who, self.limits = intake, session, casting, who, limits
        self.questions, self.parting, self.coordinating = questions, parting, coordinating

    def represent(self, person: str = "") -> Mapping[str, Any]:
        who = take(self.representatives, "act-as-a-representative", representative=person, person=person)
        weighed = take(self.priorities, "prioritize-what-competes-for-attention", person=person)
        return {"person": person, "representative": done(who) or {"person": person}, "priorities": done(weighed), "steps": listing([who, weighed])}

    def stand_in(self, role: str, population: Mapping[str, Any], count: int = 1, examples: Sequence[Mapping[str, Any]] = (),
                 seed: int = 0) -> Mapping[str, Any]:
        """The people a measurement needs when the real ones cannot be asked: a cast of ``count`` simulated people of ``role`` drawn from ``population``,
        each a Representative declaration marked as simulated."""
        cast = take(self.casting, "simulate-people-for-measurement", role=role, population=population, count=count, examples=examples, seed=seed)
        return {"people": list(done(cast) or []), "steps": listing([cast])}

    def receive(self, person: str = "") -> Sequence[Mapping[str, Any]]:
        return list(done(take(self.intake, "take-in-requests-once", person=person)) or [])

    def conversation_parts(self, conversation: Any, message: Any, judge: Optional[Callable[[Any], Any]] = None) -> Mapping[str, Any]:
        """Whom one message of a conversation of any humans and AIs is for, and the part each AI that answers has in it (Give each participant a part in a conversation)."""
        found = take(self.parting, "give-each-participant-a-part-in-a-conversation", conversation=conversation, message=message, judge=judge)
        return {**dict(done(found) or {}), "steps": listing([found])}

    def coordinate_request(self, running: Any, request: Any, intent_owner: str = "", may_change_running: str = "intent-owner",
                           judge: Optional[Callable[[Any], Any]] = None) -> Mapping[str, Any]:
        """How one new request relates to the requests still running (Coordinate requests that run at the same time)."""
        found = take(self.coordinating, "coordinate-requests-that-run-at-the-same-time", running=running, request=request, intent_owner=intent_owner,
                     may_change_running=may_change_running, judge=judge)
        return {**dict(done(found) or {}), "steps": listing([found])}

    def converse(self, front_door: Callable[[str], Any], lines: Iterable[str], out: TextIO, person: str = "") -> Mapping[str, Any]:
        """The interactive entry: AI Session Experience (its terminal) reads what the person types, sends each line through ``front_door`` and draws the work and any question."""
        held = take(self.session, "work-with-the-ai-during-a-session", method="converse", front_door=front_door, lines=lines, out=out, viewer_id=person)
        return {"exit_code": done(held), "steps": listing([held])}

    def decide(self, signal: Mapping[str, Any], person: str = "") -> Mapping[str, Any]:
        found = take(self.judgment, "decide-when-to-ask-a-person", signal=signal, person=person)
        return {"decision": done(found), "steps": listing([found])}

    def who_answers(self, pending: Mapping[str, Any], person: str = "") -> Mapping[str, Any]:
        """Who answers one pending input of a solution, the person or their AI representative, and in what form. The person's Representative gives the standing answers it holds
        (its preferences' ``standing_answers``: names of inputs the person already settled), so an input the person decided once is not put to them again."""
        who = take(self.representatives, "act-as-a-representative", representative=person, person=person)
        held = ((done(who) or {}).get("preferences") or {}).get("standing_answers") or ()
        chosen = take(self.who, "choose-who-answers-a-pending-input", pending=pending, person=person, context={"standing": list(held)})
        return {"answer": done(chosen), "steps": listing([who, chosen])}

    def confirmations(self, pending: Sequence[Mapping[str, Any]], person: str = "", history: Optional[Mapping[str, Mapping[str, int]]] = None, interruptions: int = 0) -> Mapping[str, Any]:
        """Which of the answers an AI gave along one path the person confirms now, in one batch, which afterwards and which not at all (Limit confirmations along a path). A topic the person's
        Representative holds a standing answer for is not asked, except before a step that cannot be undone."""
        who = take(self.representatives, "act-as-a-representative", representative=person, person=person)
        held = {str(n) for n in ((done(who) or {}).get("preferences") or {}).get("standing_answers") or ()}
        given = [dict(p, answer=dict(p.get("answer") or {}, chance_wrong=0.0)) if str(p.get("topic") or p.get("id")) in held else p for p in pending]
        chosen = take(self.limits, "limit-confirmations-along-a-path", pending=given, history=history or {}, interruptions=interruptions)
        return {**dict(done(chosen) or {}), "steps": listing([who, chosen])}

    def next_question(self, questions: Sequence[Mapping[str, Any]], person: str = "", history: Optional[Mapping[str, Any]] = None, now: str = "", invited: bool = False) -> Mapping[str, Any]:
        """The one open question worth this person's attention now, or none (Ask the question that matters most). Nobody is blocked on it, so silence is a good answer; what a piece of work is
        stopped on goes through ``order_asks``. A question the person's Representative holds a standing answer for is not asked."""
        who = take(self.representatives, "act-as-a-representative", representative=person, person=person)
        held = {str(n) for n in ((done(who) or {}).get("preferences") or {}).get("standing_answers") or ()}
        chosen = take(self.questions, "ask-the-question-that-matters-most", questions=[q for q in questions if str(q.get("id")) not in held], history=history or {}, now=now, invited=invited)
        return {**dict(done(chosen) or {}), "steps": listing([who, chosen])}

    def order_asks(self, asks: Sequence[Mapping[str, Any]], person: str = "", stated: Optional[Mapping[str, Any]] = None, batch_limit: int = 0,
                   now: str = "") -> Mapping[str, Any]:
        """The asks to put in front of the person, in order. Judgment Calls decides for each ``ask`` (``id``, a risk ``severity`` and ``reason`` and the fields
        Prioritization reads) whether to ask at all; those it will ask go to Prioritization, which orders them by what they unblock, their deadline and what the
        person stated, and with a ``batch_limit`` puts only that many in front of the person and holds the rest with why. The others are listed with the decision."""
        decided = [(a, take(self.judgment, "decide-when-to-ask-a-person", signal=a, person=person)) for a in asks]
        will_ask = [dict(a, kind=str(a.get("kind") or "ask")) for a, d in decided if (done(d) or {}).get("decision") == "ask"]
        others = [{"id": str(a.get("id")), "decision": (done(d) or {}).get("decision"), "reason": d.reason} for a, d in decided if (done(d) or {}).get("decision") != "ask"]
        ordered = (take(self.priorities, "prioritize-what-competes-for-attention", person=person, candidates=will_ask, subject="asks", stated=stated, batch_limit=batch_limit, now=now)
                   if will_ask else skipped("prioritize-what-competes-for-attention", "Judgment Calls decided to ask about nothing"))
        answer = done(ordered) or {}
        return {"asks": list(answer.get("ordered") or []), "held": list(answer.get("held") or []), "not_asked": others,
                "steps": listing([step for _, step in decided] + [ordered])}

    def learn(self, person: str = "", feedback: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        if not feedback:
            return {"proposed": None, "steps": listing([skipped("learn-from-feedback", "no feedback was given")])}
        proposed = take(self.feedback, "learn-from-feedback", person=person, feedback=feedback)
        if proposed.status != DONE:
            return {"proposed": None, "steps": listing([proposed, skipped("apply-changes-to-esoi-specifications", "no proposed edit to apply")])}
        asked = take(self.judgment, "decide-when-to-ask-a-person", signal={"severity": "none", "reason": "a change to specs or metrics from feedback"}, person=person)
        if asked.status != DONE:      # no decision is not a yes: nothing is applied that nobody decided on
            return {"proposed": done(proposed), "steps": listing([proposed, asked, skipped("apply-changes-to-esoi-specifications", "Judgment Calls could not decide")])}
        if (done(asked) or {}).get("decision") != "proceed":      # whether to ask is Judgment Calls' decision; by default no approval step
            return {"proposed": done(proposed), "decision": done(asked), "steps": listing([proposed, asked, skipped("apply-changes-to-esoi-specifications", "Judgment Calls asked first")])}
        change = done(proposed) or {}
        edits = [e for e in (change.get("edits") or [change.get("edit")]) if e]      # feedback that names several corrections (a weight and a threshold) proposes several edits: each is applied
        applied = [take(self.esoi, "apply-changes-to-esoi-specifications", change=dict(change, edit=e)) for e in edits] or [skipped("apply-changes-to-esoi-specifications", "no proposed edit to apply")]
        return {"proposed": change, "steps": listing([proposed, asked] + applied)}
