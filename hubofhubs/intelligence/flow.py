"""IntelligenceComposition."""
from typing import Any, Callable, List, Mapping, Optional, Sequence
from esoi import implementation
from esoi import Lazy
from hubofhubs.consciousness.representatives.quality import resolve_profile
from hubofhubs.intelligence.critical_thinking.interface import CriticalThinking
from hubofhubs.intelligence.critical_thinking.what_work_settles.around_work import kept_line
from hubofhubs.intelligence.higher_mind.interface import HigherMind
from hubofhubs.consciousness.judgment_calls.interface import JudgmentCalling
from hubofhubs.consciousness.prioritization.interface import Prioritizing
from hubofhubs.intelligence.proactivity.interface import Proactive
from hubofhubs.intelligence.proactivity.triggers import attach_events, candidate_of, in_priority_order
from hubofhubs.intelligence.mind.interface import Reasoning
from hubofhubs.intelligence.nervous_system.interface import RiskWatching
from hubofhubs.intelligence.subconscious.interface import Remembering
from hubofhubs.self.steps import DONE, Step, listing, skipped, support, take
from hubofhubs.self.steps import done
from hubofhubs.intelligence.mind.flow import outside_of


def most_important(long_view: Mapping[str, Any]) -> Optional[Mapping[str, Any]]:
    """The objective the person cares about most, as Prioritization ordered them; with no order, the first of the hierarchy."""
    rows = long_view.get("objectives") or []
    first = ((long_view.get("priority") or {}).get("ordered") or [{}])[0].get("id")
    return next((r for r in rows if str(r.get("id")) == str(first)), rows[0] if rows else None)


@implementation("turn-a-request-into-a-response", "intelligence")
class IntelligenceComposition:
    """One request through Intelligence: Higher Mind gives the long view, Critical Thinking translates the request into a target with a budget,
    the Subconscious prepares information, the Mind plans, delegates and writes, and Critical Thinking checks the goal and the response quality.
    When Goal Completion says the goal is unmet the flow returns to the Planner with what failed, within the attempts the budget allows; when the
    budget or the authority runs out it goes to Judgment Calls. Proactivity says what is due without being asked, the Nervous System gives each waiting item that carries a deadline the severity of leaving it waiting (its ``inaction_cost``, set as the item's ``risk_severity``), and Prioritization, which
    Consciousness gives the person's priorities, says what matters first among the due work and the other work that is waiting."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, higher: Lazy[HigherMind], subconscious: Lazy[Remembering], critical: Lazy[CriticalThinking], mind: Lazy[Reasoning],
                 judgment: Lazy[JudgmentCalling], proactivity: Lazy[Proactive], priorities: Lazy[Prioritizing], watch: Lazy[RiskWatching] = None):
        self.higher, self.subconscious, self.critical, self.mind = higher, subconscious, critical, mind
        self.judgment, self.proactivity, self.priorities, self.watch = judgment, proactivity, priorities, watch

    def with_inaction_cost(self, items: Sequence[Mapping[str, Any]], now: str = "") -> List[Mapping[str, Any]]:
        """Each waiting item that carries a ``deadline`` (or ``overdue``) and no ``risk_severity`` of its own, with the severity the Nervous System gives the cost of leaving it waiting (its
        ``inaction_cost`` signal, read from the item's own due fields), so Prioritization orders by it. An arm of the Nervous System that sends no ``inaction_cost`` signal (the consent gate sends one
        signal with no class) adds nothing, and an item that carries no due field is left as it is: nothing is invented."""
        if self.watch is None:
            return list(items)
        out: List[Mapping[str, Any]] = []
        for item in items:
            if item.get("risk_severity") or not (item.get("deadline") or item.get("overdue")):
                out.append(item)
                continue
            digest = support(self.watch, "signal-risks-before-risky-steps", method="digest", user_message=str(item.get("title") or item.get("id") or ""), step=1, max_steps=1,
                             plan_action="read", plan_goal="check the waiting work")
            report = support(self.watch, "signal-risks-before-risky-steps", digest=done(digest), evidence={"waiting": [dict(item)], "now": now}) if digest.status == DONE else digest
            found = report.output if report.status == DONE else None
            cost = next((s.severity for s in getattr(found, "signals", (found,)) if getattr(s, "risk_class", "") == "inaction_cost"), None)
            out.append({**item, "risk_severity": cost} if cost else item)
        return out

    def proactive(self, schedules: Sequence[Mapping[str, Any]], now: str = "", person: str = "", candidates: Sequence[Mapping[str, Any]] = (),
                  stated: Optional[Mapping[str, Any]] = None, events: Sequence[Mapping[str, Any]] = ()) -> Sequence[Mapping[str, Any]]:
        """What to do unasked, most important first: Proactivity says which standing work is due (the events a consumer pulled through Body's Intake Sources
        count as events of the schedules that name their source), Prioritization puts the due work and ``candidates`` (the other work waiting, such as open
        asks) in order for this person, and the triggers come back in that order with each one's rank and reason. Without Prioritization the due order stays."""
        due = take(self.proactivity, "start-standing-work-when-due", schedules=attach_events(schedules, events), now=now)
        triggers = list(done(due) or [])
        waiting = self.with_inaction_cost([candidate_of(t, schedules) for t in triggers] + list(candidates), now)      # the cost of waiting, from the Nervous System, before anything is ordered
        ordered = take(self.priorities, "prioritize-what-competes-for-attention", person=person, candidates=waiting, stated=stated, now=now)
        return in_priority_order(triggers, waiting[len(triggers):], done(ordered))

    def process(self, request: str, person: str = "", representative: Optional[Mapping[str, Any]] = None,
                priorities: Optional[Mapping[str, Any]] = None, cancelled: Optional[Callable[[], bool]] = None,
                objectives: Sequence[Mapping[str, Any]] = (), stated: Optional[Mapping[str, Any]] = None, now: str = "",
                records: Any = None, own_passes: Optional[Mapping[str, Callable[..., Mapping[str, Any]]]] = None, knowledge: str = "retrieved",
                ask: Optional[Callable[[str], str]] = None, handled: Sequence[str] = (), evidence: Optional[Mapping[str, Any]] = None) -> Mapping[str, Any]:
        view = support(self.higher, "keep-working-toward-what-matters-beyond-the-request", request=request, person=person, objectives=objectives, stated=stated, now=now)
        long_view = done(view) or {}
        prepared = support(self.subconscious, "prepare-information-for-the-mind", method="prepare", request=request,
                        **({"records": records, "knowledge": knowledge} if records is not None else {}))
        briefs = (done(prepared) or {}).get("solutions") or {}
        found = support(self.critical, "think-critically-about-a-request", method="specified")
        specified, kept = done(found), tuple      # what is specified where this work happens is read before it, and what this work settles is specified beside it
        ready = done(prepared)
        if specified is not None:
            ready = {**dict(ready or {}), "specified": specified.bearing(request)}
            kept = specified.beside({"words": request, "person": person, "today": now})      # a turn that is stopped drops what is not written yet
        considered_step = (support(self.critical, "think-critically-about-a-request", method="consider", request=request, briefs=briefs, own_passes=own_passes, ask=ask)
                           if briefs.get("solutions") else skipped("think-critically-about-a-request", "the request concerns no solution of the consumer's records"
                                                                   if records is not None else "no ESOI specifications were given"))
        considered = {**dict(done(considered_step) or {}), "prompts": {b["solution_id"]: b.get("prompt", "") for b in briefs.get("solutions") or []}}
        own_targets = [{**dict(f.get("target") or {}), "solution_id": f["solution_id"], "name": f.get("name", "")}
                       for f in considered.get("findings") or [] if f.get("applies") is not False]
        translated = support(self.critical, "think-critically-about-a-request", method="translate", request=request, parent=most_important(long_view),
                          **({"solutions": own_targets} if own_targets else {}))
        target = (done(translated) or {}).get("target")
        profile_inputs = {"representative": representative, "guidance": long_view.get("guidance"), "priorities": priorities}
        budget = dict((target or {}).get("budget") or {})
        attempts = int(budget.get("attempts") or 1)
        log: List[Step] = [view, prepared, considered_step, translated]
        with_solutions = {"considered": considered} if considered.get("findings") else {}
        pieces_checked: Step = skipped("think-critically-about-a-request", "no piece is tied to a solution")
        unmet: Optional[Mapping[str, Any]] = None
        outside: Optional[Mapping[str, Any]] = None
        checked: Step = skipped("think-critically-about-a-request", "the mind produced nothing to check")
        text, results, escalation, stopped = "", [], None, ""
        for attempt in range(1, max(attempts, 1) + 1):
            thought = take(self.mind, "plan-and-respond-to-a-request", request=request, authority=representative, target=target, guidance=long_view.get("guidance"),
                           profile=resolve_profile(**profile_inputs), prepared=ready, unmet=unmet, outside=outside, budget=budget,
                           cancelled=cancelled, handled=handled, evidence=evidence, **with_solutions)
            thinking = done(thought) or {}
            text, results = thinking.get("text", ""), thinking.get("results", [])
            evidence = " ".join(str(i.get("url", "")) + " " + str(i.get("snippet", "")) for r in results for i in r.get("items") or ())
            checked = support(self.critical, "think-critically-about-a-request", method="evaluate", request=request, response=text, target=target, evidence=evidence,
                           outcome={"text": text, "refused": next((r["refused"] for r in results if r.get("refused")), ""),
                                    "error": next((r["error"] for r in results if r.get("error")), ""),
                                    "terms": (done(prepared) or {}).get("terms") or []}, **profile_inputs)
            log += [thought, checked]
            goal = (done(checked) or {}).get("goal")
            short: List[Mapping[str, Any]] = []
            if with_solutions:      # each piece against its own solution's target: a piece short of it returns to the Planner like an unmet goal
                pieces_checked = support(self.critical, "think-critically-about-a-request", method="check_pieces", results=results, considered=considered)
                log.append(pieces_checked)
                verdict = done(pieces_checked) or {}
                short = [p for p in verdict.get("pieces") or [] if p.get("met") is False]
                if short or (verdict.get("combined") or {}).get("met") is False:
                    goal = {"met": False, "reason": "; ".join([f"{p['solution_id']}: {p.get('reason') or 'short of its target'}" for p in short]
                                                              + list((verdict.get("combined") or {}).get("reasons") or []))}
            if goal is None or goal.get("met"):      # met, or no check to replan on
                break
            if any(r.get("final") for r in results):
                stopped = "final"      # a worker's own plain message is the answer and a second attempt would meet the same fact
                break
            if any(r.get("unavailable") for r in results):
                stopped = "unavailable"      # a worker that only enriches could not run: another attempt would meet the same wall, so the answer is what there is
                break
            if any(r.get("refused") in ("authority", "cancelled", "asked") for r in results):
                stopped = next(r["refused"] for r in results if r.get("refused") in ("authority", "cancelled", "asked"))
                break      # a person's decision, a missing authority or a cancel: another attempt would be refused the same way
            if attempt >= attempts:
                stopped = "budget"
                break
            unmet = {"results": results, "short": short, "reason": goal.get("reason", "")}      # the Mind's Replanning solution reads from these which pieces did not deliver
            outside = outside_of(results)
        if with_solutions:      # what the passes and the last checks taught, written back for the next request's prompts
            log.append(support(self.critical, "think-critically-about-a-request", method="write_back", considered=considered, checked=done(pieces_checked) or {}, today=now[:10]))
        if stopped and stopped not in ("cancelled", "unavailable", "asked", "final"):      # for these the answer already says what to do
            asked = support(self.judgment, "decide-when-to-ask-a-person", signal={"severity": "none", "reason": (done(checked) or {}).get("goal", {}).get("reason", "")},
                         person=str((representative or {}).get("person", "")), context={"stopped": stopped})
            log.append(asked)
            escalation = done(asked)
        reason = str(((done(checked) or {}).get("goal") or {}).get("reason") or "")
        missing = [r for r in results if r.get("unavailable")]
        if missing and not text.strip():      # nothing else answered: the answer is the plain fact and how to enable it
            text = " ".join(f"I could not answer this because {r['unavailable']} could not run here. To enable it, {r.get('how', 'see `ahohs --help`')}." for r in missing[:1])
            notes = []
        else:      # an answer exists but part of it could not be looked up: one line, with how to enable it
            notes = [f"{r['unavailable']} could not run here, so this answer is weaker. To enable it, {r.get('how', 'see `ahohs --help`')}." for r in missing]
        lines = kept.drop() if stopped == "cancelled" and specified is not None else kept()
        text = "\n\n".join(part for part in (specified.fitting(text, lines) if lines else text, kept_line(lines)) if part.strip())
        return {"answer": text, "kept": list(lines), "results": results, "attempts": attempt, "stopped": stopped, "escalation": escalation, "steps": listing(log),
                "reason": reason, "notes": list(dict.fromkeys(notes)),
                **({"considered": considered} if with_solutions else {})}
