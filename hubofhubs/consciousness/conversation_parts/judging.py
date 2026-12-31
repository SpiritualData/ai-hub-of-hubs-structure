"""The hub's judge of how a new request relates to running ones: one question to the model of the ``request_coordination`` role (the fast tier). No model is named here."""
import inspect
import json
from typing import Any, Callable

from hubofhubs.consciousness.conversation_parts.overlap import RelationNeeded
from hubofhubs.world.model_plumbing.model_tier_chooser import role_tiers
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

ROLE = "request_coordination"
MAX_JUDGED = 12          # the latest running requests shown to the model; an older one runs alongside
TEXT_CHARS = 600         # what the model reads of one request

def described(one: Any) -> dict:
    facts = {"from": one.asker_name or one.asker, "to_ai": one.ai_name or one.ai, "said": one.text[:TEXT_CHARS]}
    if one.changing:
        facts["changing"] = list(one.changing)
    return facts


def prompt_for(question: RelationNeeded) -> str:
    request, running = question.request, question.running[-MAX_JUDGED:]
    new = described(request)
    if question.intent_owner:
        new["from_the_person_whose_project_this_is"] = request.asker == question.intent_owner
    lines = []
    for number, one in enumerate(running, 1):
        facts = {**described(one), "same_person_as_new_request": bool(request.asker) and one.asker == request.asker, "allowed": list(question.allowed[one.id])}
        if request.replied_to_message and request.replied_to_message in (one.id, *one.message_ids):
            facts["new_request_replies_to_it"] = True
        lines.append(f"{number}. {json.dumps(facts, ensure_ascii=False)}")
    return brief_text("relation_judge", {"request": json.dumps(new, ensure_ascii=False), "running": "\n".join(lines)})


def answer_of(reply: Any, question: RelationNeeded) -> dict:
    """The model's reply as ``{running id: answer}``; raises when it is not the JSON asked for."""
    text = str(reply or "")
    said = json.loads(text[text.index("{"):text.rindex("}") + 1])
    running = question.running[-MAX_JUDGED:]
    return {one.id: said[str(number)] for number, one in enumerate(running, 1) if str(number) in said}


def relation_judge(plumbing_or_ask: Any) -> Callable[[RelationNeeded], Any]:
    """The judge to hand to ``coordinate``: over Model Plumbing (``.ask(prompt, tier)``, on the tier of the role) or a plain ``ask(prompt)`` that the caller has bound to a
    fast model. When ``ask`` is awaited, so is the judge (use ``how_it_relates_awaited``)."""
    def judge(question: RelationNeeded) -> Any:
        prompt = prompt_for(question)
        if hasattr(plumbing_or_ask, "ask"):
            reply = plumbing_or_ask.ask(prompt, role_tiers.tier_for(ROLE))
        else:
            reply = plumbing_or_ask(prompt)
        if not inspect.isawaitable(reply):
            return answer_of(reply, question)

        async def awaited() -> dict:
            return answer_of(await reply, question)
        return awaited()
    return judge
