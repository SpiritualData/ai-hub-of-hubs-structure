"""What a conversation and one of its messages are, as plain facts. A chat of one person with one AI, with several AIs, a direct, group, mentor, team or public chat is the same
``Conversation`` with other values, so nothing that reads one asks what sort of chat it is. Standard library only.

The words are ESOI's: a participant is of the kind an operator is (``human`` or ``AI``); the **intent owner** has the intent the message is about; the **actors** are the AIs that carry
the answer out; an AI that acts for the intent owner is that person's **delegate**."""
from dataclasses import dataclass, fields
from typing import Any, FrozenSet, Mapping, Optional, Tuple

HUMAN, AI = "human", "AI"
WHEN_ADDRESSED, WHEN_RELEVANT, ALWAYS = "when-addressed", "when-relevant", "always"      # when an AI answers although other people are there
SETTINGS = (WHEN_ADDRESSED, WHEN_RELEVANT, ALWAYS)


def words(value: Any) -> Tuple[str, ...]:
    """A tuple of texts without blanks, from one text, any iterable or nothing."""
    listed = (value,) if isinstance(value, str) else (value or ())
    return tuple(dict.fromkeys(str(one).strip() for one in listed if one is not None and str(one).strip()))


def made(kind: type, facts: Any) -> Any:
    """``facts`` as ``kind``: one already made is kept, and of a mapping only the fields ``kind`` has are read; a field that is None counts as not given."""
    return facts if isinstance(facts, kind) else kind(**{f.name: facts[f.name] for f in fields(kind) if facts.get(f.name) is not None})


@dataclass(frozen=True)
class Participant:
    """One human or AI. ``acts_for`` is the person an AI stands for (empty: a character, which acts for whoever asks). ``also_ids`` name this participant alone, as its own id does;
    ``also_names`` are other names people call it. ``area`` and ``description`` say what an AI is for, so a judgement can tell which one fits."""
    id: str
    name: str = ""
    kind: str = HUMAN
    acts_for: str = ""
    area: str = ""
    description: str = ""
    also_ids: Tuple[str, ...] = ()
    also_names: Tuple[str, ...] = ()

    def __post_init__(self):
        for name in ("id", "name", "acts_for", "area", "description"):
            object.__setattr__(self, name, str(getattr(self, name) or "").strip())
        for name in ("also_ids", "also_names"):
            object.__setattr__(self, name, words(getattr(self, name)))
        object.__setattr__(self, "kind", AI if self.kind == AI else HUMAN)

    @property
    def is_ai(self) -> bool:
        return self.kind == AI


@dataclass(frozen=True)
class ConversationMessage:
    """One message. ``from_ai``: an AI wrote it, whoever's account it came through. ``mentions`` are the ids it names; ``replied_to`` is whose message it answers, with
    ``replied_to_name`` as quoted and ``replied_to_ai`` when that message was an AI's (an id can be shared by a person and their AI). ``answered_last`` is the AI the sender
    was last answered by, ``answering`` the ids of the AIs writing a reply to something the sender asked, or whose answer to them is the latest message."""
    sender: str
    text: str = ""
    from_ai: bool = False
    mentions: Tuple[str, ...] = ()
    replied_to: str = ""
    replied_to_name: str = ""
    replied_to_ai: bool = False
    answered_last: str = ""
    answering: Tuple[str, ...] = ()

    def __post_init__(self):
        for name in ("sender", "text", "replied_to", "replied_to_name", "answered_last"):
            object.__setattr__(self, name, str(getattr(self, name) or "").strip())
        object.__setattr__(self, "mentions", words(self.mentions))
        object.__setattr__(self, "answering", words(self.answering))


@dataclass(frozen=True)
class Conversation:
    """Who takes part, and the parameters every chat differs by.

    ``answers``: when an AI answers while other people are there (one of ``SETTINGS``; anything else counts as ``when-addressed``).
    ``open_to_others``: people who are not listed can read it.
    ``takes_up_requests``: where AIs may speak unasked, a request for work that names nobody is taken up by one of them.
    ``intent_owner``: who has the intent the conversation serves; empty means whoever writes.
    ``called``: the words that call any AI of the conversation ("AI, could you ...").
    ``stand_in``: the AI that answers such a call when no AI takes part."""
    participants: Tuple[Participant, ...] = ()
    answers: str = WHEN_ADDRESSED
    open_to_others: bool = False
    takes_up_requests: bool = False
    intent_owner: str = ""
    called: Tuple[str, ...] = ("AI",)
    stand_in: Optional[Participant] = None

    def __post_init__(self):
        object.__setattr__(self, "participants", tuple(made(Participant, one) for one in self.participants or ()))
        object.__setattr__(self, "answers", self.answers if self.answers in SETTINGS else WHEN_ADDRESSED)
        object.__setattr__(self, "intent_owner", str(self.intent_owner or "").strip())
        object.__setattr__(self, "called", words(self.called))
        object.__setattr__(self, "stand_in", made(Participant, self.stand_in) if self.stand_in else None)

    @property
    def ais(self) -> Tuple[Participant, ...]:
        return tuple(one for one in self.participants if one.is_ai)

    @property
    def humans(self) -> Tuple[Participant, ...]:
        return tuple(one for one in self.participants if not one.is_ai)

    @property
    def human_ids(self) -> FrozenSet[str]:
        return frozenset(i for one in self.humans for i in (one.id, *one.also_ids))

    def ai(self, ident: str) -> Optional[Participant]:
        return next((one for one in self.ais if ident and ident in (one.id, *one.also_ids)), None)

    def human(self, ident: str) -> Optional[Participant]:
        return next((one for one in self.humans if ident and ident in (one.id, *one.also_ids)), None)

    def alone(self, person: str) -> bool:
        """Whether no other human is here to be spoken to, so what ``person`` writes can only be for an AI."""
        me = self.human(person)
        return not self.open_to_others and all(one is me for one in self.humans)

    def asker(self, message: ConversationMessage) -> str:
        """The person a message comes from: its sender, or the person the AI that wrote it acts for."""
        writer = self.ai(message.sender)
        return writer.acts_for if writer and message.from_ai else message.sender

    def owner_of(self, message: ConversationMessage) -> str:
        """The intent owner of what the message is about: the one stated for the conversation, else the person it comes from."""
        return self.intent_owner or self.asker(message)


def conversation_of(facts: Any) -> Conversation:
    return made(Conversation, facts)


def message_of(facts: Any) -> ConversationMessage:
    return made(ConversationMessage, facts)


__all__ = ["AI", "ALWAYS", "Conversation", "HUMAN", "ConversationMessage", "Participant", "SETTINGS", "WHEN_ADDRESSED", "WHEN_RELEVANT", "conversation_of", "message_of"]
