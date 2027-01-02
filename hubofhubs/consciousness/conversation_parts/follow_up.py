"""Whether words are said to an AI that is answering their writer, or that they name in passing, or to the people in the chat.

``just_answered`` finds the AIs whose answer the writer may still be speaking to. ``follow_up_judge`` answers the ``does-it-follow-up`` judgement of ``addressing.settle`` with
one question to a fast model that is shown who is here and what was said. When it can't tell, the words are for the people: an AI that stays quiet can be named, one that butts
in can't be unheard. No model is named here."""
import inspect
import json
from dataclasses import dataclass
from typing import Any, Callable, List, Mapping, Sequence, Tuple

from hubofhubs.consciousness.conversation_parts.addressing import JudgementNeeded
from hubofhubs.consciousness.conversation_parts.named_in_text import named_anywhere
from hubofhubs.consciousness.conversation_parts.naming import speaker_label
from hubofhubs.consciousness.conversation_parts.participants import Conversation
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

RECENT_MINUTES = 24 * 60      # an answer older than this is no longer being talked to unless it is named
TEXT_CHARS = 600              # what the model reads of one message


@dataclass(frozen=True)
class EarlierMessage:
    """One message before the one judged. ``replied_to_id`` is the message it answers; ``minutes_ago`` how long before the judged message it was written."""
    id: str
    sender: str
    text: str = ""
    from_ai: bool = False
    name: str = ""
    replied_to_id: str = ""
    minutes_ago: float = 0.0


def just_answered(earlier: Sequence[EarlierMessage], sender: str) -> Tuple[str, ...]:
    """The AIs that answered ``sender`` lately with no other person having said anything since, in the order they answered."""
    theirs = {one.id for one in earlier if one.sender == sender and not one.from_ai}
    found: List[str] = []
    for one in reversed(earlier):
        if not one.from_ai and one.sender != sender or one.minutes_ago > RECENT_MINUTES:
            break
        if one.from_ai and one.replied_to_id in theirs and one.sender not in found:
            found.append(one.sender)
    return tuple(reversed(found))


def ago(minutes: float) -> str:
    return "just now" if minutes < 2 else f"{round(minutes)} minutes earlier" if minutes < 90 else f"{round(minutes / 60)} hours earlier"


def prompt_for(question: JudgementNeeded, conversation: Conversation, earlier: Sequence[EarlierMessage], writing: Mapping[str, str]) -> str:
    """``writing``: for each AI now writing a reply to the sender, what the sender asked it."""
    writer = conversation.human(question.message.sender)
    people = [one.name for one in conversation.humans if one.id != question.message.sender]
    ais, said = [], []
    newest = next((one.sender for one in reversed(earlier) if one.from_ai), "")
    named = named_anywhere(conversation, question.message.text)
    for number, one in enumerate(question.candidates, 1):
        state = {"is_writing_a_reply_to": writing[one.id][:TEXT_CHARS]} if one.id in writing else {"has_just_answered_them": True} if one.id in question.message.answering else {}
        if len(question.candidates) > 1 and newest in (one.id, *one.also_ids):
            state["gave_the_newest_answer"] = True
        if one in named:
            state["named_in_the_message"] = True
        ais.append(f"{number}. {json.dumps({'ai': speaker_label(one.name, True), **state}, ensure_ascii=False)}")
    for one in earlier:
        said.append(json.dumps({"from": speaker_label(one.name, one.from_ai), "when": ago(one.minutes_ago), "said": one.text[:TEXT_CHARS]}, ensure_ascii=False))
    message = {"from": speaker_label(writer.name if writer else ""), "said": question.message.text[:TEXT_CHARS]}
    return brief_text("follow_up_judge", {"listed": json.dumps(people, ensure_ascii=False), "running": "\n".join(ais), "conversation": "\n".join(said),
                                          "message": json.dumps(message, ensure_ascii=False)})


def answer_of(reply: Any, question: JudgementNeeded) -> List[str]:
    """The ids of the AIs the words are said to; raises when the reply is not the JSON asked for."""
    text = str(reply or "")
    said = json.loads(text[text.index("{"):text.rindex("}") + 1])
    return [one.id for number, one in enumerate(question.candidates, 1) if said.get(str(number)) == "ai"]


def follow_up_judge(ask: Callable[[str], Any], conversation: Conversation, earlier: Sequence[EarlierMessage], writing: Mapping[str, str] = {}) -> Callable[[JudgementNeeded], Any]:
    """The judge of ``does-it-follow-up``. ``ask`` is bound by the caller to a fast model; when it is awaited, so is the judge."""
    def judge(question: JudgementNeeded) -> Any:
        prompt = prompt_for(question, conversation, earlier, writing)
        reply = ask(prompt)
        if not inspect.isawaitable(reply):
            return answer_of(reply, question)

        async def awaited() -> List[str]:
            return answer_of(await reply, question)
        return awaited()
    return judge
