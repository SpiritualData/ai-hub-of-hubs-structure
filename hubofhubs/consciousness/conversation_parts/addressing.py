"""Whom a message is for, and the part each AI that answers has in it. One rule for every chat, read top to bottom in ``settle``:

  1. An AI the message mentions, or whose message it answers, is addressed and answers. A mention counts by its id or by the name written after the "@".
  2. A message that opens by calling AIs without a mention is answered by each it names ("Ann's AI and Ben's AI, ..."), and by one where it names none ("AI, could you ...").
     An AI named further in is asked where the words want something from it ("can Ann's AI tell us?") and not where they are about it ("I asked Ann's AI"), which takes judgement.
  3. Where other people are there, the conversation's setting says whether an AI may answer unasked: never, when relevant to its area, or always. An AI does not answer the
     person it acts for unasked there, since what that person says to others is not said to their own AI.
  4. A person alone with AIs is never met with silence: when nothing above chose one, the one that fits answers.
  5. What an AI wrote reaches another AI only by a mention with its id or a reply, so two AIs never set each other off.
  6. Words from a person an AI is still answering, or has just answered with nothing said since, naming nobody, are for that AI when they are said to it
     ("only 3" after "suggest 10", "the later one" after "which Saturday?") and not to the people there, whatever the setting. Words that open with a person's name are theirs.

What takes judgement is asked of the caller as a ``JudgementNeeded`` and never guessed: no judge, a failing judge or an odd answer means "not relevant" and "no request", and for which one fits, the
AI the person was talking with, else the first. Nothing here calls a model or reads anything. Standard library only."""
import inspect
import logging
import re
from dataclasses import asdict, dataclass, replace
from typing import Any, Awaitable, Callable, Generator, Iterable, List, Optional, Tuple, Union

from hubofhubs.consciousness.conversation_parts.named_in_text import GREETING, NOT_TALKED_ABOUT, WORD_ENDS, called_in_opening, either, named_anywhere, written_mentions
from hubofhubs.consciousness.conversation_parts.naming import names_of, plain
from hubofhubs.consciousness.conversation_parts.participants import ALWAYS, WHEN_ADDRESSED, Conversation, ConversationMessage, Participant

logger = logging.getLogger("hubofhubs.consciousness.conversation_parts")

WHICH_ARE_RELEVANT, WHICH_ONE_FITS, IS_IT_A_REQUEST = "which-are-relevant", "which-one-fits", "is-it-a-request"
DOES_IT_FOLLOW_UP = "does-it-follow-up"
ADDRESSED, CALLED, REQUESTED, ALONE, RELEVANT, EVERY = "addressed", "called", "requested", "alone", "relevant", "always"
FOLLOWED_UP = "followed-up"
ALSO_WORDS = frozenset("will mark may grace hope joy faith bill rob sue pat art drew chase grant frank rich jack dawn rose summer june april august sunny star sky ray gene dean miles max an so my see ai".split())
# After a person's name, a word that speaks about them: "Sam is late", "Sam and I", "Sam likes tea", "Sam can't eat nuts" (but "Sam can you ..." is said to them).
NOT_ABOUT_THEM = (NOT_TALKED_ABOUT + r"(?!\s+(?i:and|or|also|just|(?:can|could|would|will|should|may|might|must|do|does|did|won|don|doesn|cannot)(?:n?['\u2019]?t)?(?!\s+(?:you|u)(?!\w))"
                  r"|(?!thanks|yes|this|as|perhaps|always|sometimes|its)[a-z]+s)(?![\w'\u2019]))")
UNASKED = frozenset({RELEVANT, EVERY})


@dataclass(frozen=True)
class JudgementNeeded:
    """One judgement the caller is asked for. ``which-are-relevant``: the ids of the ``candidates`` whose area the message falls in. ``which-one-fits``: the id of the one that
    should answer. ``is-it-a-request``: whether the message asks for work. ``does-it-follow-up``: the ids of the ``candidates`` the message is said to, and not to the people there."""
    kind: str
    message: ConversationMessage
    candidates: Tuple[Participant, ...] = ()


@dataclass(frozen=True)
class ConversationPart:
    """The part of one AI (an actor) in answering one message.

    ``because``: why it answers. ``asker``: who wrote. ``intent_owner``: whose intent it is. ``acts_for``: whom it acts for. ``delegate``: it acts for the intent owner.
    ``readers``: everyone who reads the answer, the person an AI stands for included; what the answer rests on must be open to all of them, and ``open_to_others`` adds the public.
    ``shared``: anyone but the asker reads it. ``records_of``: whose private records it may use, which is nobody once the answer is shared.
    ``conversation_only``: it speaks unasked, so it rests on the conversation alone."""
    id: str
    because: str
    asker: str
    intent_owner: str
    acts_for: str
    delegate: bool
    readers: Tuple[str, ...]
    open_to_others: bool
    shared: bool
    records_of: str
    conversation_only: bool


@dataclass(frozen=True)
class Addressing:
    """Whom a message is for: the ``parts`` of the AIs that answer, in the order they take part, and the ``people`` it names."""
    parts: Tuple[ConversationPart, ...] = ()
    people: Tuple[str, ...] = ()

    @property
    def unasked(self) -> Tuple[str, ...]:
        return tuple(one.id for one in self.parts if one.because in UNASKED)

    def with_unasked(self, granted: int) -> "Addressing":
        """At most ``granted`` of the AIs that speak unasked; one that was asked is never dropped."""
        kept = set(self.unasked[:max(granted, 0)])
        return replace(self, parts=tuple(one for one in self.parts if one.because not in UNASKED or one.id in kept))

    def as_data(self) -> dict:
        return {"parts": [asdict(one) for one in self.parts], "people": list(self.people), "unasked": list(self.unasked)}


Judge = Callable[[JudgementNeeded], Any]
AsyncJudge = Callable[[JudgementNeeded], Union[Any, Awaitable[Any]]]


def is_addressed(one: Participant, message: ConversationMessage, human_ids: Iterable[str]) -> bool:
    """Whether the message mentions this AI or answers it. An id it shares with a person names the person, unless the text has the AI's own handle ("@Ann (AI)") or the message
    answered was an AI's and quotes no other name."""
    shared = {one.acts_for, *human_ids}
    own = {one.id, *one.also_ids} - shared
    names = names_of(one)
    if message.replied_to in own or own.intersection(message.mentions):
        return True
    theirs = {one.id, *one.also_ids, one.acts_for} - own - {""}
    if message.replied_to_ai and message.replied_to in theirs:
        quoted = plain(message.replied_to_name).lower()
        if not quoted or quoted in {n.lower() for n in names}:
            return True
    return bool(names and theirs.intersection(message.mentions) and re.search(rf"@\s*(?:{either(names)})\s*\(AI\)", message.text, re.IGNORECASE))


def people_named(conversation: Conversation, message: ConversationMessage) -> Tuple[str, ...]:
    """The people the message mentions or answers. A mention by an id a person shares with their AI, written only as the AI's handle ("@Ann (AI)"), is not of the person."""
    written = set() if message.from_ai else {one.id for group in written_mentions(conversation, message.text) if len(group) == 1 for one in group}
    without = re.sub(r"@[^@\n]{1,80}?\(AI\)", "", message.text, flags=re.IGNORECASE)
    handled = {one.acts_for for one in conversation.ais if without != message.text and is_addressed(one, replace(message, replied_to=""), conversation.human_ids)}
    named = []
    for one in conversation.humans:
        ids = {one.id, *one.also_ids}
        only_the_ai = bool(ids & handled) and not any(re.search(rf"@\s*{re.escape(name)}", without, re.IGNORECASE) for name in names_of(one))
        if one.id in written or (ids.intersection(message.mentions) and not only_the_ai) or (message.replied_to in ids and not message.replied_to_ai):
            named.append(one.id)
    return tuple(named)


def opens_with(text: str, who: str) -> bool:
    """Whether the text opens by speaking to ``who`` (a pattern): only the opening is an address, further in it is talk about them."""
    return bool(re.match(rf"\s*(?:{GREETING}(?:{who})(?![\w'\u2019])|(?:{who})(?![\w'\u2019-]){NOT_TALKED_ABOUT})", text))


def speaks_to_a_person(conversation: Conversation, message: ConversationMessage) -> bool:
    """Whether the text opens by speaking to another person here by name ("Marcus, could you ...", "Marcus bring some cups"). It takes judgement where the next word speaks about them
    ("Marcus can't eat nuts" may be said to an AI), and where the name is also an ordinary word ("Will you ...") with no comma after it."""
    others = [n for one in conversation.humans if one.id != message.sender for name in names_of(one) for n in (name, name.split()[0])]
    clear = [n for n in others if n.lower() not in ALSO_WORDS]
    return bool(others) and bool(re.match(rf"\s*(?:{GREETING}(?i:{either(others)}){WORD_ENDS}{NOT_TALKED_ABOUT}|(?i:{either(others)})\s*[,:]|{GREETING}?(?i:{either(clear) or '(?!)'}){WORD_ENDS}{NOT_ABOUT_THEM})",
                                          message.text))


def calls_any(conversation: Conversation, text: str) -> bool:
    """Whether the text opens by calling whichever AI is here."""
    if not conversation.called:
        return False
    who = either(conversation.called)
    return opens_with(text, who) or bool(re.match(rf"\s*(?:{GREETING}(?i:{who}){WORD_ENDS}{NOT_TALKED_ABOUT}|(?i:{who})\s*[,:])", text)) or bool(re.match(rf"\s*(?:@[^,.!?\n]{{1,40}}?\s+)?(?i:and)\s+(?:the\s+)?(?:{who})\s+(?i:should|please|can|could|will)(?!\w)", text))


def the_one_that_fits(candidates: List[Participant], message: ConversationMessage) -> Generator[JudgementNeeded, Any, Participant]:
    """One of the candidates. No judgement is asked for when there is one, when the text opens with the name of one, or when nothing is known of what any is for."""
    named = [one for one in candidates if names_of(one) and opens_with(message.text, f"(?i:{either(names_of(one))})")]
    if len(named) == 1:
        return named[0]
    if len(candidates) > 1 and message.text and any(one.area or one.description for one in candidates):
        said = str((yield JudgementNeeded(WHICH_ONE_FITS, message, tuple(candidates))) or "")
        chosen = next((one for one in candidates if said and said == one.id), None)
        if chosen:
            return chosen
    return next((one for one in candidates if message.answered_last and message.answered_last in (one.id, *one.also_ids)), candidates[0])


def part_of(conversation: Conversation, message: ConversationMessage, one: Participant, because: str) -> ConversationPart:
    """What ``one`` answers as, for whom, and before whom."""
    asker, owner = conversation.asker(message), conversation.owner_of(message)
    acts_for = one.acts_for or asker
    readers = tuple(dict.fromkeys(i for i in (asker, *(h.id for h in conversation.humans if h is not conversation.human(asker)), one.acts_for) if i))
    shared = conversation.open_to_others or readers != (asker,)
    unasked = because in UNASKED
    return ConversationPart(id=one.id, because=because, asker=asker, intent_owner=owner, acts_for=acts_for, delegate=bool(owner) and acts_for == owner, readers=readers,
                open_to_others=conversation.open_to_others, shared=shared, records_of="" if shared or unasked else asker, conversation_only=unasked)


def settle(conversation: Conversation, message: ConversationMessage) -> Generator[JudgementNeeded, Any, Addressing]:
    """The rule of the module's text. Yields each judgement it needs and is sent the answer (None when there is none), so a caller that waits and one that does not run the same rule."""
    human_ids, ais = conversation.human_ids, conversation.ais
    writer = conversation.ai(message.sender) if message.from_ai else None
    people = people_named(conversation, message)
    because = {one.id: ADDRESSED for one in ais if one is not writer and is_addressed(one, message, human_ids)}
    if not message.from_ai:
        alone = conversation.alone(message.sender)
        for group in written_mentions(conversation, message.text):
            if group[0].is_ai and not because.keys() & {one.id for one in group}:
                because[(yield from the_one_that_fits(list(group), message)).id] = ADDRESSED
        by_name = []
        for group in called_in_opening(conversation, message.text):
            if not because.keys() & {one.id for one in group}:
                by_name.append((yield from the_one_that_fits(list(group), message)).id)
        if by_name:
            because.update(dict.fromkeys(by_name, ADDRESSED if because else CALLED))
            return Addressing(tuple(part_of(conversation, message, one, because[one.id]) for one in ais if one.id in because), people)
        if not because:
            called, why = [], CALLED
            if calls_any(conversation, message.text):
                called = list(ais) or ([conversation.stand_in] if conversation.stand_in else [])
            elif message.text and ais and not alone and conversation.takes_up_requests and conversation.answers != WHEN_ADDRESSED:
                if (yield JudgementNeeded(IS_IT_A_REQUEST, message)) is True:
                    called, why = list(ais), REQUESTED
            if called:
                one = yield from the_one_that_fits(called, message)
                return Addressing((part_of(conversation, message, one, why),), people)
        named = named_anywhere(conversation, message.text) if message.text else ()
        if alone and len(named) < 2:      # a person alone is answered anyway
            named = ()
        busy = tuple(one for one in ais if (one in named if named else one.id in message.answering))
        if not because and not people and message.text and busy and not (alone and len(ais) == 1) and not speaks_to_a_person(conversation, message):
            said = yield JudgementNeeded(DOES_IT_FOLLOW_UP, message, busy)
            followed = set(said) if isinstance(said, (list, tuple, set, frozenset)) else set()
            if followed:
                return Addressing(tuple(part_of(conversation, message, one, CALLED if named else FOLLOWED_UP) for one in busy if one.id in followed), people)
        others = [one for one in ais if one.id not in because and (alone or one.acts_for != message.sender)]
        if conversation.answers == ALWAYS:
            because.update({one.id: EVERY for one in others})
        elif conversation.answers != WHEN_ADDRESSED and message.text:
            judged = tuple(one for one in others if one.area)
            said = (yield JudgementNeeded(WHICH_ARE_RELEVANT, message, judged)) if judged else None
            relevant = set(said) if isinstance(said, (list, tuple, set, frozenset)) else set()
            because.update({one.id: RELEVANT for one in judged if one.id in relevant})
        if not because and alone and ais:
            one = yield from the_one_that_fits(list(ais), message)
            because[one.id] = ALONE
    return Addressing(tuple(part_of(conversation, message, one, because[one.id]) for one in ais if one.id in because), people)


def whom_it_is_for(conversation: Conversation, message: ConversationMessage, judge: Optional[Judge] = None) -> Addressing:
    """``settle`` with a judge that answers at once. A judge that raises has given no answer."""
    rule, said = settle(conversation, message), None
    while True:
        try:
            question = rule.send(said)
        except StopIteration as done:
            return done.value
        try:
            said = judge(question) if judge else None
        except Exception:  # noqa: BLE001 (no judgement is a stated case of the rule)
            logger.warning("no judgement for %s", question.kind, exc_info=True)
            said = None


async def whom_it_is_for_awaited(conversation: Conversation, message: ConversationMessage, judge: Optional[AsyncJudge] = None) -> Addressing:
    """``settle`` with a judge whose answer may have to be awaited."""
    rule, said = settle(conversation, message), None
    while True:
        try:
            question = rule.send(said)
        except StopIteration as done:
            return done.value
        try:
            said = judge(question) if judge else None
            said = await said if inspect.isawaitable(said) else said
        except Exception:  # noqa: BLE001 (no judgement is a stated case of the rule)
            logger.warning("no judgement for %s", question.kind, exc_info=True)
            said = None
