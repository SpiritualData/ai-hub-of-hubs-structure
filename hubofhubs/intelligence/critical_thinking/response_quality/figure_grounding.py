"""Holds a response's figures to the evidence: a sentence that states a figure the evidence does not hold is a finding, and ``repair`` takes it out.

Rule: a figure in a reply (a count, a rate, a day of the month) must come from the evidence: what the turn read, the context it was handed, or the person's own message. A figure
from nowhere (an old count recalled from memory, a target that no read shows, a date moved to another record) is how a status answer goes wrong, and a prompt line asking the model not to
leaks. The code reads digits only, never meaning: a sentence or bullet with a figure that no read holds is dropped; the rest of the reply stays. A reply that would be left empty is kept
whole (nothing is better than a blank), and a drafted deliverable (copy the person asked to have written) is not touched, since its numbers are the copy's own.
"""
from __future__ import annotations

import re
from datetime import datetime, timezone
from functools import lru_cache
from typing import Any, Iterable, List, Mapping, Optional, Sequence, Tuple
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError, available_timezones

from esoi import implementation

from hubofhubs.intelligence.critical_thinking.decision_check.sentence_ends import AFTER_END
from hubofhubs.intelligence.critical_thinking.response_quality.date_arithmetic import time_between, today_of, without_implied_years
from hubofhubs.intelligence.critical_thinking.response_quality.machine_paths import RECORD_ID

FIGURE = re.compile(r"\d+(?:[.,]\d+)?")
SENTENCE_END = re.compile(AFTER_END + r"\s+(?=[A-Z0-9*\"'(\[])")
LIST_NUMBER = re.compile(r"^\s*(?:[-*•]\s*)?\d+[.)]\s+")
READ_ITEM_CHARS = 2500
CONTEXT_CHARS = 5000


def evidence_of(gathered: Iterable[Any], context_view: str, user_message: str) -> str:
    """What the turn read, as one text: each gathered result (its first ``READ_ITEM_CHARS`` characters), the start of the context it was handed, and the person's message."""
    parts: List[str] = [str(user_message or ""), str(context_view or "")[:CONTEXT_CHARS]]
    for item in gathered or []:
        if isinstance(item, Mapping) and not item.get("planner_only"):
            parts.append(str(item.get("tool_text") or item.get("text") or "")[:READ_ITEM_CHARS])
    return "\n".join(parts)


#: A clock time: "15:00", "3:00 PM", "3 pm", and the first time of a range that shares the meridiem of its second ("3:00 to 4:00 PM").
CLOCK = re.compile(r"(?<![\d:.])(\d{1,2})(?::([0-5]\d))?(?!\d)(?:\s*([ap])\.?m\b\.?)?", re.I)
RANGE_JOIN = re.compile(r"^\s*(?:to|until|till|and|-|\u2013)\s*$", re.I)


def clock_times(text: str) -> List[Tuple[int, int, int, bool]]:
    """Every clock time in ``text`` as ``(start, end, minutes after midnight, whether its half of the day was stated)``. A time with a colon and no am or pm
    is read as written on a 24-hour clock and marked unstated; a bare number with no colon counts only when am or pm follows it. The first time of a range
    takes the am or pm of the second when it has none of its own ("3:00 to 4:00 PM")."""
    found = []
    for match in CLOCK.finditer(text or ""):
        hour, minute, half = int(match.group(1)), match.group(2), (match.group(3) or "").lower()
        if (minute is None and not half) or hour > 23 or (half and not 1 <= hour <= 12):
            continue
        found.append([match.start(), match.end(), hour, int(minute or 0), half])
    for index in range(len(found) - 1):
        here, after = found[index], found[index + 1]
        if not here[4] and after[4] and here[2] <= 12 and RANGE_JOIN.match(text[here[1]:after[0]]):
            same_half = here[2] == 12 or (after[2] != 12 and here[2] <= after[2])     # "12:00 to 1:00 PM" and "3:00 to 4:00 PM" share it; "11:00 to 1:00 PM" starts in the morning
            here[4] = after[4] if same_half else ("a" if after[4] == "p" else "p")
    out = []
    for start, end, hour, minute, half in found:
        hour24 = hour if not half else (hour % 12) + (12 if half == "p" else 0)
        out.append((start, end, hour24 * 60 + minute, bool(half)))
    return out


#: The parts of the world a time zone id starts with ("Asia/Dubai"); ids like "Etc/GMT+4" name no place.
ZONE_AREAS = ("Africa", "America", "Antarctica", "Asia", "Atlantic", "Australia", "Europe", "Indian", "Pacific")
#: Time zone abbreviations people write, each as one zone that uses it.
ZONE_LETTERS = {"UTC": "UTC", "GMT": "Etc/GMT", "ET": "America/New_York", "EST": "America/New_York", "EDT": "America/New_York", "CT": "America/Chicago", "PT": "America/Los_Angeles",
                "PST": "America/Los_Angeles", "PDT": "America/Los_Angeles", "MT": "America/Denver", "CET": "Europe/Paris", "CEST": "Europe/Paris", "IST": "Asia/Kolkata"}


@lru_cache(maxsize=1)
def zone_places() -> Tuple[Mapping[str, str], "re.Pattern[str]"]:
    """``({lowercased place: zone id}, the pattern that finds a place)``: the city each time zone is named after, from the system's own time zone data."""
    places = {name.rsplit("/", 1)[-1].replace("_", " ").lower(): name for name in sorted(available_timezones()) if name.split("/")[0] in ZONE_AREAS}
    return places, re.compile(r"\b(?:" + "|".join(re.escape(place) for place in sorted(places, key=len, reverse=True)) + r")\b", re.I)


def zone_offsets(text: str) -> set:
    """The minutes from UTC, today, of every time zone ``text`` names: by its id, by the city the zone is named after, or by its abbreviation."""
    places, pattern = zone_places()
    names = {places[match.group(0).lower()] for match in pattern.finditer(str(text or "").replace("_", " "))}
    names |= {ZONE_LETTERS[word] for word in re.findall(r"\b[A-Z]{2,4}\b", str(text or "")) if word in ZONE_LETTERS}
    now, out = datetime.now(timezone.utc), set()
    for name in names:
        try:
            out.add(int(now.astimezone(ZoneInfo(name)).utcoffset().total_seconds() // 60))
        except (ZoneInfoNotFoundError, ValueError, AttributeError):
            continue
    return out


def converted_times(evidence: str, moments: set) -> Tuple[set, set]:
    """``(the clock times that are an evidence time read in another time zone the evidence names, the figures that state such a difference or offset in hours)``. A person
    who asks what 6 pm in Dubai is for them is told a time no record holds; it is arithmetic on two zones and a time that are held, so it is checked by doing it."""
    offsets = zone_offsets(evidence) if moments else set()
    shifts = {a - b for a in offsets for b in offsets if a != b}
    if not shifts:
        return set(), set()
    hours = {abs(minutes) / 60 for minutes in shifts | offsets}
    stated = {f"{h:g}" for h in hours} | {str(int(h)) for h in hours} | {str(round(h % 1 * 60)) for h in hours if h % 1}
    return {(moment + shift) % 1440 for moment in moments for shift in shifts}, stated


def without_supported_clock_times(piece: str, evidence_minutes: set) -> str:
    """``piece`` with each clock time removed that the evidence holds as the same moment of the day, however either one writes it (15:00 and 3:00 PM are one
    moment), so its digits are not then read as figures the evidence lacks. A time the evidence does not hold stays and is judged as figures."""
    out, last = [], 0
    for start, end, minutes, stated in clock_times(piece):
        if minutes in evidence_minutes:
            out.append(piece[last:start])
            last = end
    return "".join(out) + piece[last:]


def times_elsewhere(message: str, now: Any) -> str:
    """Each clock time a message names, read in the place it names and in the person's own zone (``now``: their present time, with its offset), worked out here because a model gets the
    direction of a shift wrong. "" when the message names no time or no single place with another time."""
    offset = getattr(now, "utcoffset", lambda: None)()
    moments = [minutes for _, _, minutes, _ in clock_times(message or "")]
    if offset is None or not moments:
        return ""
    own = int(offset.total_seconds() // 60)
    places, pattern = zone_places()
    named = list(dict.fromkeys(match.group(0).lower() for match in pattern.finditer(message or "")))
    if len(named) != 1:
        return ""
    there = int(now.astimezone(ZoneInfo(places[named[0]])).utcoffset().total_seconds() // 60)
    if there == own:
        return ""

    def read(minutes: int) -> str:
        day = {-1: " the day before", 0: " the same day", 1: " the day after"}[minutes // 1440]
        return f"{minutes % 1440 // 60:02d}:{minutes % 60:02d}{day}"

    place, shift = named[0].title(), own - there
    lines = [f"{m // 60:02d}:{m % 60:02d} in {place} is {read(m + shift)} where they are; {m // 60:02d}:{m % 60:02d} where they are is {read(m - shift)} in {place}." for m in dict.fromkeys(moments)]
    return (f"WORKED OUT BY CODE, with the clocks as they stand today: where they are it is {abs(shift) / 60:g} hours {'later' if shift > 0 else 'earlier'} than in {place}. " + " ".join(lines))


#: Public emergency and crisis lines: general knowledge like the name of a country, never a figure about the person's records.
PUBLIC_LINES = r"(?:988|911|112|999|000|111|116[ -]?123|13[ -]?11[ -]?14|741[ -]?741|(?:1[ -])?800[ -]273[ -](?:8255|TALK))"
#: Such a line where the text tells the reader to reach it ("call or text 988", "988 or 911", "text HOME to 741741", "the 988 Lifeline"), and "24/7". A count that
#: happens to be 999 ("999 subscribers") is not one: it follows no such word.
REACHING = re.compile(rf"(?:\b(?:call|text|dial|phone|ring|contact)\b[^.!?\d]{{0,40}}|\b(?:or|and|to)\s+)[*_\[]*\b{PUBLIC_LINES}\b"
                      rf"|\b{PUBLIC_LINES}\b[*_\]]*(?=[^.!?\d]{{0,30}}\b(?:lifeline|crisis|emergency|helpline|hotline|samaritans)\b)", re.I)
TELLS_TO_REACH = re.compile(r"\b(?:call|text|dial|phone|ring|contact|lifeline|crisis|emergency|helpline|hotline)\b", re.I)
ALL_HOURS = re.compile(r"\b24/7\b")


def without_public_lines(text: str) -> str:
    """``text`` without the public emergency lines it tells the reader to reach, so that no safety sentence is judged as a figure the evidence lacks."""
    text = ALL_HOURS.sub("", text or "")
    return REACHING.sub("", text) if TELLS_TO_REACH.search(text) else text


def figures_of(text: str) -> List[str]:
    return FIGURE.findall(LIST_NUMBER.sub("", without_public_lines(RECORD_ID.sub("", text or ""))))      # the digits of a record id state no amount


def figure_value(figure: str) -> str:
    """A figure by value: leading zeros and a thousands comma aside, so "06" (in "2026-11-06") holds "6" (in "6 November") and "1,000" holds "1000"."""
    plain = figure.replace(",", "") if re.fullmatch(r"\d{1,3}(?:,\d{3})+", figure) else figure
    whole, dot, rest = plain.partition(".")
    return (whole.lstrip("0") or "0") + (dot + rest if dot else "")


#: The most stated figures a total is sought among (every subset is tried, so the count is kept small).
MAX_ADDENDS = 10


def number_of(figure: str) -> Optional[float]:
    try:
        return float(figure_value(figure))
    except ValueError:
        return None


def sums_of(values: List[float]) -> set:
    """Every sum of two or more of ``values``."""
    found = set()
    for mask in range(1, 1 << len(values)):
        if mask & (mask - 1):
            found.add(round(sum(values[i] for i in range(len(values)) if mask >> i & 1), 6))
    return found


def listed_totals(evidence: str) -> set:
    """The totals of figures the evidence lists together: for each line of the evidence that holds between two and ``MAX_ADDENDS`` figures, every sum
    of two or more of them. A reply that adds up a list it was shown states such a total without repeating the list."""
    totals: set = set()
    for line in str(evidence or "").split("\n"):
        values = [n for n in (number_of(f) for f in dict.fromkeys(figures_of(line))) if n is not None]
        if 2 <= len(values) <= MAX_ADDENDS:
            totals |= sums_of(values)
    return totals


def worked_out(text: str, held: set, totals: Optional[set] = None) -> set:
    """The figures of ``text`` that the evidence does not hold but the reply itself works out from figures the evidence does hold, and that the reply
    also states: the sum of two or more of them ("210, 380, 45 and 120, 755 in all"), the sum of figures one line of the evidence lists together
    (``totals``), or the difference of two figures that are held or are such a sum
    ("1,245 left of 2,000"). Arithmetic on stated, supported figures is checked here by doing it; a figure reached no such way stays unsupported."""
    stated = list(dict.fromkeys(figure_value(f) for f in figures_of(text)))
    known = [v for v in stated if v in held]
    supported = [n for n in (number_of(v) for v in known) if n is not None]
    values = supported[:MAX_ADDENDS]      # every sum of these is tried, which grows fast; a difference is of two only, so it is tried for all
    wanted = {v: number_of(v) for v in stated if v not in held and number_of(v) is not None}
    derived: set = set()
    sums = sums_of(values) | set(totals or ())      # of figures the reply states, or of figures one line of the evidence lists together
    for value, number in wanted.items():
        if round(number, 6) in sums:
            derived.add(value)
    pool = supported + [wanted[v] for v in derived]
    differences = {round(abs(a - b), 6) for a in pool for b in pool if a != b}
    for value, number in wanted.items():
        if value not in derived and round(number, 6) in differences:
            derived.add(value)
    return derived


def cut_unsupported(text: str, evidence: str) -> Tuple[str, List[str]]:
    """``(the reply without its unsupported sentences, the figures that were unsupported)``, even when nothing is left. Sentences are cut at line ends and sentence ends; a figure
    is supported when the same number occurs in the evidence as a whole number."""
    held = {figure_value(f) for f in FIGURE.findall(evidence or "")} | {figure_value(f) for f in re.findall(r"\d+", evidence or "")}
    moments = {minutes for _, _, minutes, _ in clock_times(evidence or "")}
    converted, differences = converted_times(evidence or "", moments)      # an evidence time read in another named time zone, and the hours between the two
    moments, held = moments | converted, held | differences
    today, _ = today_of(evidence or "")
    held = held | time_between(str(text or ""), today)
    held = held | worked_out(str(text or ""), held, listed_totals(evidence))      # a total or a remainder worked out from supported figures
    kept: List[str] = []
    removed: List[str] = []
    for raw_line in str(text or "").split("\n"):
        numbered = LIST_NUMBER.match(raw_line)
        prefix, line = (numbered.group(0), raw_line[numbered.end():]) if numbered else ("", raw_line)         # "1. " opens a list item; it is not the end of a sentence
        pieces = SENTENCE_END.split(line) if line.strip() else [line]
        survivors = []
        for piece in pieces:
            bad = [f for f in figures_of(without_implied_years(without_supported_clock_times(piece, moments), today)) if figure_value(f) not in held]
            if bad:
                removed.extend(bad)
            else:
                survivors.append(piece)
        if survivors or not line.strip():
            kept.append(prefix + " ".join(survivors) if survivors else raw_line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(kept)).strip(), removed


def strip_unsupported(text: str, evidence: str) -> Tuple[str, List[str]]:
    """``(the reply without its unsupported sentences, the figures that were unsupported)``; a reply that would be left empty is kept whole, with no figures reported."""
    result, removed = cut_unsupported(text, evidence)
    return (result, removed) if result else (str(text or ""), [])


@implementation("judge-response-quality", "grounded_figures")
class GroundedFigures:
    """A response holds when every figure in it occurs in the evidence text; ``repair`` drops each sentence that states one that does not."""
    REQUIRES = ()     # pure functions

    def judge(self, response: str, evidence: str = "", profile: Optional[Any] = None) -> Sequence[str]:
        """One finding per figure the evidence does not hold, unless the profile lists no such criterion."""
        if profile is not None and getattr(profile, "criterion", None) and profile.criterion("faithfulness to evidence") is None:
            return []
        return self.critique(response, evidence)

    def critique(self, answer: str, evidence: str = "") -> Sequence[str]:
        return [f"figure not in the evidence: {figure}" for figure in dict.fromkeys(cut_unsupported(answer, evidence)[1])]

    def repair(self, response: str, evidence: str = "") -> str:
        return strip_unsupported(response, evidence)[0]

    def rate(self, work: str, questions: Any, scale: Any, context: str = "", perspective: Optional[Any] = None,
             blind: bool = True, ask: Optional[Any] = None) -> Any:
        """No rater in this arm: a deterministic criterion check gives a level no stated scale, so it fails closed rather than guess one."""
        return {"ratings": [], "passes": False, "unreadable": "no rater in this arm"}
