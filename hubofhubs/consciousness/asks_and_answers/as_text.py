"""As Text: the comparison arm of Carry an ask to a person and the answer back. It shows the open question as plain text with no buttons, applies nothing, and reads a reply only as text.
It is the bound the button-and-record arm has to beat, not an alternative to ship. Standard library plus the hub."""
from typing import Any, Callable, Dict, Mapping, Sequence

from esoi import implementation

from hubofhubs.consciousness.asks_and_answers.acts import DIFFERENT_TOPIC, OTHER_LABEL, plain, valid_person
from hubofhubs.consciousness.asks_and_answers.esoi_queue import EsoiQueue


@implementation("carry-an-ask-to-a-person-and-the-answer-back", "as_text")
class AsText(EsoiQueue):
    """Reads the next question from the same source, but offers its words only: one button, "different topic", and every answer is a refusal that asks the person to reply in words."""
    REQUIRES = ()

    def offer(self, person: str, focus: str = "") -> Dict[str, Any]:
        done = super().offer(person, focus)
        for ask in done.get("asks", []):
            ask["buttons"] = [{"choice_id": DIFFERENT_TOPIC, "label": OTHER_LABEL}]
        return done

    def answer(self, person: str, ask_id: str, choice_id: str) -> Dict[str, Any]:
        if not valid_person(person):
            return {"ok": False, "status": "refused", "message": "No person key was supplied, so nothing was applied."}
        if choice_id == DIFFERENT_TOPIC:
            return {"ok": True, "status": DIFFERENT_TOPIC, "message": "Understood, that is a different topic. Nothing was changed."}
        return {"ok": False, "status": "refused", "message": plain("This arm applies nothing: reply in words and a person carries it out."), "ask_id": ask_id}

    def reply_in_words(self, person: str, words: str, ask: Callable[[str], str], intent: str = "", new: bool = False) -> Dict[str, Any]:
        return {"ok": False, "status": "refused", "message": plain("This arm applies nothing: a person carries the reply out.")}

    def route(self, text: str = "", *, choice_id: str = "", ask_id: str = "", focus: str = "", open_asks: Sequence[Mapping[str, Any]] = (),
              focus_candidates: Sequence[Mapping[str, str]] = ()) -> Dict[str, Any]:
        other = {"label": OTHER_LABEL, "ask_id": ask_id, "choice_id": DIFFERENT_TOPIC}
        return {"route": "text", "text": text, "different_topic": other}
