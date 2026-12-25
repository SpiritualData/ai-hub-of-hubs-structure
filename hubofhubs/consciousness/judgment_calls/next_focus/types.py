"""The value that passes between the steps of comparing. Frozen; a changed one is made with ``dataclasses.replace``."""
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Option:
    """One thing that could be done next, with what comparing finds out about it."""
    id: str                             # ESOI's id of it, or one made from its words for a new one
    text: str
    source: str                         # one of options.SOURCES
    note: str = ""                      # what it is for, where that is known
    new: bool = False                   # thought of here, so ESOI does not hold it yet
    can: bool = True                    # whether the person can do it now
    helps: int = 0                      # 0 to 4, judged by itself
    group: str = "do it"                # the kind of thing it is
    points: float = 0.0                 # comparisons won among the strongest
    assumes: str = ""                   # something it needs to be true that nothing written says
