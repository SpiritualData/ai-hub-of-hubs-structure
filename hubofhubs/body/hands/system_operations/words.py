"""The words of SystemOperating's interface: an operation a system offers, one passage a read gave, and the account of what a call did.

They are plain data, so a product states what it offers without importing a flow, and every step of a request reads the same account. Standard library only."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Optional, Tuple

#: What carrying out an operation does to the system or to the world, from the least to the most a person may want to be asked about.
READS, ADDS, CHANGES, REMOVES, HANDS_ON, SENDS, SPENDS = "reads", "adds", "changes", "removes", "hands_on", "sends", "spends"
EFFECTS = (READS, ADDS, CHANGES, REMOVES, HANDS_ON, SENDS, SPENDS)
#: What can't simply be taken back, reaches other people or costs money: the system keeps such a change for the person's yes, however plainly it was asked for.
NEEDS_A_YES = (REMOVES, SENDS, SPENDS)

#: What became of one call. ``already_so``: it was asked for and was true before. ``waiting``: a person has to say yes first. ``handed_on``: another worker has it, and it is not finished.
#: ``unknown``: a change was sent and nobody knows whether it happened, so it is neither reported as done nor sent again.
DONE, ALREADY_SO, WAITING, HANDED_ON, REFUSED, FAILED, UNKNOWN = "done", "already_so", "waiting", "handed_on", "refused", "failed", "unknown"
STATES = (DONE, ALREADY_SO, WAITING, HANDED_ON, REFUSED, FAILED, UNKNOWN)


@dataclass(frozen=True)
class Operation:
    """One thing a system lets the AI do. Reads and changes are declared alike, in one list. ``open`` is whether it can be carried out for this person now; one that cannot is
    still listed, with ``closed_because`` in words a person can read, so the AI knows before it promises anything."""
    name: str
    does: str                                   # one sentence: what is so once it is carried out
    serves: str = ""                            # the requests it is for
    not_for: str = ""                           # the nearest requests it is not for, and what serves them
    inputs: Mapping[str, Any] = field(default_factory=dict)      # a JSON schema
    effect: str = READS
    open: bool = True
    closed_because: str = ""
    ends_only_talk: bool = False                # it returns the conversation to doing, so it alone may be carried out while they want only to talk
    places: Tuple[str, ...] = ()                # the inputs that only name the record it is done in, which the records may call something else than the person does
    finds: bool = False                         # a read that only finds which record is meant, so what it gives is no answer to anything by itself
    only_shows: bool = False                    # it only puts something before the person, who confirms or drops it there: nothing changes by it, so nobody has to have asked for it
    proposable: bool = False                    # a change the AI may put before the person unasked: the system shows it with its values and makes it only after their yes (its ``hold``)

    explains_itself: bool = False               # a read of the system's own documentation for a question, given in its first required input
    always: str = ""                            # a limit that holds whether or not it is called, so that a reply may state it

    def __post_init__(self) -> None:
        if self.effect not in EFFECTS:
            raise ValueError(f"{self.name}: effect {self.effect!r} is not one of {', '.join(EFFECTS)}")
        if not self.open and not self.closed_because:
            raise ValueError(f"{self.name}: an operation that is not open says why in closed_because")

    def missing(self, given: Mapping[str, Any]) -> Tuple[str, ...]:
        """The required inputs that ``given`` does not hold, so a call can be answered with what it lacks instead of an error of the code behind it."""
        return tuple(name for name in self.inputs.get("required") or () if given.get(name) in (None, ""))


@dataclass(frozen=True)
class Passage:
    """Something a read gave, with what a reader needs in order to say it truthfully: who wrote it, the day it is about and the day it was written. An empty field means the
    system does not know, and is never filled by a guess."""
    text: str
    where: str = ""                             # the record it is from, by the name a person knows it by
    written_by: str = ""
    about: str = ""                             # the day it is about, as far as it is stated (a day with no year stays without one)
    written_on: str = ""
    reference: str = ""                         # what opens the record
    open_to_all: bool = False                   # whether everybody who reads the conversation may see it; the system says so, and silence means no


@dataclass(frozen=True)
class Receipt:
    """What one call did, stated by the system that did it. A reply says of an action only what a receipt says. ``said`` is what is now so, in a sentence a person can read, naming
    what was changed. A read that failed is ``failed`` with ``why``, never a ``done`` with no passages: finding nothing and not being able to look are different facts."""
    operation: str
    state: str
    effect: str = READS
    said: str = ""
    why: str = ""                               # for refused, failed and waiting
    passages: Tuple[Passage, ...] = ()
    total: Optional[int] = None                 # how many there are, when known, so a part is never taken for the whole
    missing: Tuple[str, ...] = ()               # inputs the call lacked
    reference: str = ""                         # what opens the changed record, the ask or the handed-on work
    inputs: Mapping[str, Any] = field(default_factory=dict)      # what the call was given, so the same change is recognized
    words: str = ""                             # the person's words a change rested on
    open_to_all: bool = False                   # whether everybody who reads the conversation may see ``said`` of a read; the system says so, and silence means no
    raises: str = ""                            # what the change may leave out of step with it, for the reply to look at and offer, never to change by itself
    shown: bool = False                         # the person sees ``said`` beside the reply, with a way to correct it, so the reply doesn't repeat it

    def __post_init__(self) -> None:
        if self.state not in STATES:
            raise ValueError(f"{self.operation}: state {self.state!r} is not one of {', '.join(STATES)}")
        if self.state in (REFUSED, FAILED, WAITING, UNKNOWN) and not (self.why or self.missing):
            raise ValueError(f"{self.operation}: a call that is {self.state} says why")
        if self.effect != READS and self.state in (DONE, ALREADY_SO, HANDED_ON) and not self.said:
            raise ValueError(f"{self.operation}: a change says what is now so")

    @property
    def partial(self) -> bool:
        """A read that gave fewer than there are."""
        return self.effect == READS and self.state == DONE and self.total is not None and len(self.passages) < self.total
