"""The values that pass between the steps of choosing and applying. Frozen; a changed one is made with ``dataclasses.replace``."""
from collections.abc import Mapping
from dataclasses import dataclass, fields
from typing import Any, Dict, Iterator, Optional, Tuple


@dataclass(frozen=True)
class Option:
    """One thing that could be done next. ``id`` is made from its words, so the same words are the same option in whatever order they arrive."""
    id: str
    text: str
    source: str                         # one of options.SOURCES
    question: str = ""                  # the application question of its solution
    solution_id: str = ""
    intent_id: str = ""
    minutes: Optional[float] = None
    note: str = ""
    can: bool = True                    # whether the person can do it now
    helps: int = 0                      # 0 to 4, judged by itself
    group: str = "do it"                # the kind of thing it is
    points: float = 0.0                 # comparisons won among the strongest
    also: Tuple[str, ...] = ()          # other words that said the same
    compared: bool = True
    assumes: str = ""                   # something it needs to be true that nothing written says, for one AI thought of or found


@dataclass(frozen=True)
class Question:
    """The one thing to ask the owner, and the option each answer would lead to."""
    question: str
    if_yes: str
    if_no: str


@dataclass(frozen=True)
class Recommendation:
    """One option, why, the second and why it came second, how many it was compared with, the best few and how many more there are."""
    option: Option
    reason: str
    runner_up: Option
    runner_up_reason: str
    compared: int
    best: Tuple[Option, ...]
    more: int
    question: Optional[Question] = None
    compared_by: str = "model"
    runner_up_first_if: str = ""        # what would make the second come first instead


@dataclass(frozen=True)
class Choice:
    """What was chosen, by whom, in which words. ``holds`` turns False when it can't or shouldn't be carried on, and ``ended`` says why."""
    option_id: str
    words: str
    at: str
    by: str = "owner"
    holds: bool = True
    ended: str = ""
    reason: str = ""                    # why this one rather than the other options, the Reason of the solution applied
    reason_by: str = ""                 # "owner" for their own words, "ai" for the reason the comparing drafted


@dataclass(frozen=True)
class Look:
    """One look back at a choice: did it work, and was it the right one."""
    option_id: str
    was_recommended: bool
    worked: Optional[bool]
    right: Optional[bool]
    words: str
    at: str


@dataclass(frozen=True)
class Dropped:
    """A way given up, with what was tried, over which range and what would bring it back."""
    option_id: str
    text: str
    tried: str
    over: str
    brings_back: str
    at: str


@dataclass(frozen=True)
class Record:
    """One decision as the caller keeps it: ``dataclasses.asdict`` to save it, ``record.record_of`` to read it back."""
    options: Tuple[Option, ...] = ()    # everything gathered, best first: nothing is lost
    recommended: str = ""
    reason: str = ""
    runner_up: str = ""
    runner_up_reason: str = ""
    compared: int = 0
    about: str = ""                     # what was known of the person and situation when it was last looked at
    choice: Optional[Choice] = None
    dropped: Tuple[Dropped, ...] = ()
    looked_back: Tuple[Look, ...] = ()


@dataclass(frozen=True)
class Draft:
    """AI's draft of the answer to the application question: it has no certainty until its owner has seen it."""
    question: str
    answer: str
    origin: str = "suggested"
    certainty: Optional[float] = None


@dataclass(frozen=True)
class Apply:
    """The chosen option alone, handed to the apply step."""
    option: Option
    words: str = ""
    draft: Optional[Draft] = None


@dataclass(frozen=True)
class Standing:
    """The choice or recommendation that still holds, why, and only those new options that would beat it."""
    option: Option
    choice: Optional[Choice]
    why: str
    would_beat: Tuple[Option, ...] = ()


@dataclass(frozen=True)
class Interruption:
    """Whether one of ESOI's open steps is worth asking this person about now."""
    candidate: Any = None
    why: Tuple[str, ...] = ()
    quiet: str = ""
    next_at: str = ""


@dataclass(frozen=True)
class Focus(Mapping):
    """What ``focus`` returns. It also reads as a mapping (``got["candidate"]``), the form consumers of the earlier arm use."""
    found: Any = None                               # ESOI's NextFocus
    candidate: Any = None                           # the open step worth asking about now
    why: Tuple[str, ...] = ()
    quiet: str = ""
    next_at: str = ""
    recommendation: Optional[Recommendation] = None
    standing: Optional[Standing] = None
    apply: Optional[Apply] = None
    again: str = ""                                 # why it is asked again
    known: str = ""                                 # what is held, when there is nothing to compare
    record: Record = Record()

    def __getitem__(self, name: str) -> Any:
        if name not in {f.name for f in fields(self)}:
            raise KeyError(name)
        return getattr(self, name)

    def __iter__(self) -> Iterator[str]:
        return (f.name for f in fields(self))

    def __len__(self) -> int:
        return len(fields(self))


@dataclass(frozen=True)
class Done:
    """What a change to a record gives back: whether it was made, the record, why not, and what to apply or do next."""
    ok: bool
    record: Record
    error: str = ""
    apply: Optional[Apply] = None
    next: str = ""


@dataclass(frozen=True)
class Asked:
    """Everything one call was given."""
    about: str = ""
    options: Tuple[Any, ...] = ()
    library: Tuple[Any, ...] = ()
    said_words: str = ""
    will: str = ""
    handed: Optional[Dict[str, Any]] = None
    ideas: bool = True
    reasons: Tuple[str, ...] = ()       # why the same person chose as they did elsewhere, on other intents
    now: str = ""
    invited: bool = False
