"""The hub's risk classes as ESOI risk tags: found by ESOI's Find the risk tags and applied by its Apply the risk tags. Helper code of both arms, not an arm.

Each class of the consent rules and of ``risk_prior.csv`` is one tag. Its ``applies_when`` holds the words that show it, and its settings hold the class's severity and weight. ESOI reads a
condition as one exact word, so each stem is written out with its common endings. The step is handed to ESOI as one file named ``the step``, in lower case."""
from typing import Collection, Dict, List, Mapping, NamedTuple, Sequence, Tuple

from esoi.understanding.risk_tags.interface import Found, apply_tags, find_tags
from esoi.understanding.spec_search.standards_nav import Standard, Tag

STEP = "the step"
ENDINGS = ("", "s", "es", "ed", "d", "ing", "ment", "ments")
MITIGATES = "prob-known-risk-met-unaware"


class Applied(NamedTuple):
    """What a found tag calls for: the class's default severity and weight, what it means and what showed it."""
    severity: str
    weight: float
    meaning: str
    because: str


def tag_table(words: Mapping[str, Collection[str]], prior: Mapping[str, Tuple[str, float]], meanings: Mapping[str, str], text: str = "") -> Dict[str, Tag]:
    """One tag per class, in the order of the rules and then the prior. Only the stems that occur in ``text`` become conditions, so a step is not searched for every word."""
    table = {}
    low = text.lower()
    for name in dict.fromkeys([*words, *prior]):
        severity, weight = prior.get(name, ("high", 1.0))
        shown = tuple(f"`{stem}{end}`" for stem in words.get(name, ()) if stem in low for end in ENDINGS)
        table[name] = Tag(name, MITIGATES, meanings.get(name, ""), (), settings=(f"severity={severity}", f"weight={weight}"), applies_when=shown)
    return table


def found_in(text: str, table: Mapping[str, Tag], specifications: Sequence[Mapping[str, str]] = ()) -> List[Found]:
    """The tags the words of ``text`` show, and those the step's ``specifications`` state, in the order of the table."""
    found = {one.tag: one for one in find_tags(list(specifications), {STEP: text.lower()} if text else {}, table)}
    return [found[name] for name in table if name in found]


def applied(found: Sequence[Found], table: Mapping[str, Tag]) -> Dict[str, Applied]:
    """``{class: what it calls for}`` for the found tags that are classes of the table, in the order found."""
    rules = [Standard(name, "", name, (name,), (), tag.meaning) for name, tag in table.items()]
    called = apply_tags(found, table, rules)
    settings = {(tag, setting): value for tag, setting, value in called.settings}
    meanings = {rule.id: rule.rule for rule, _ in called.rules}
    return {one.tag: Applied(settings[one.tag, "severity"], float(settings[one.tag, "weight"]), meanings.get(one.tag, ""), one.because)
            for one in found if one.tag in table}
