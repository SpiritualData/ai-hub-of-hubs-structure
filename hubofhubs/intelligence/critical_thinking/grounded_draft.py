"""A second reading of drafted sentences against the only material they may rest on: what says more than the person's words and records is taken out or written again.

``keep_to_material(ask, material, drafted, optional)`` takes the drafted items (field name to words) and returns ``{item number: {field: new words}}`` for what changed.
Finding what is unsupported is its own question, with nothing else to do in that call. An unsupported field in ``optional`` comes back empty, since no sentence is better
than one that is not so, and the others are written again and read again: one that still says too much comes back empty too, so the caller leaves its item out. ``ask`` is the model call the caller supplies (prompt in, reply text out). An unreadable reply changes nothing."""
from __future__ import annotations

import logging
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from math import log as natural_log
from typing import Any, Callable, Dict, List, Mapping, Sequence, Tuple

from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json
from hubofhubs.intelligence.critical_thinking.decision_check.failures_named import FailuresNamed

log = logging.getLogger("hubofhubs.grounded_draft")

UNSUPPORTED = """Drafted sentences are read against the only material they may rest on: the evidence, which holds the person's words and records. A claim holds when every event,
order of events, figure and request in it is in the evidence. It fails when it
- says that something happened, was decided or has changed, when the evidence only says that it may, that it should, or that something else did (a delivery that moved is not a launch that moved);
- turns one person's remark or habit into a request or into what "customers" want, or calls people interviewed beforehand customers;
- adds how something came about (that a person tried it, bought it or that it was yours), when the evidence only gives what they said;
- gives as fact a cause or an effect the evidence does not give. For an effect on a period or a deadline, look at what it is counted from: a period that starts at an event
  moves with that event, so a later event does not shorten it.
- leaves out what the evidence says beside it, where that changes what it means (a person who prefers one thing and is fine with the other is no split between them).
What an event or a lack means for the person's own goal holds when it follows from the evidence, and so does what follows from its dates and sums (what has to come later cannot
come first). A cause or an effect worded with "may" holds when it is possible by the
evidence. What to do ("settle the scent", "keep the spending under the cap") is not a claim: only what the sentence says has happened or is so can fail.
Under each claim stand the lines of the evidence closest to it. Compare every person named in the claim with what those lines say that same person did or said: asking for,
wanting, liking, being fine with, buying for others and saying what one would pay are different things, and one person is not several."""

NEAREST = 3
READINGS = 2

REWRITE = """These drafted sentences say more than the MATERIAL (the person's words and records) holds. Write each again so that it says only what the material holds.
This is what makes a sentence say more than its material:
{rules}

Under each sentence stand the lines closest to it. For each person named, use the verb of that line and no stronger one: "mentioned", "said they buy" and "likes" are never
turned into "asked for" or "wants". Leave out what the lines do not hold. A likely cause is worded with "may". Keep each the kind of sentence it is: what to do stays what to
do, in the same voice. Write no em dashes.
Return ONLY a valid JSON object: {{"fixes": [{{"index": <the number>, "words": "..."}}]}}

MATERIAL:
{material}

DRAFTED:
{drafted}

{form}"""


def keep_to_material(ask: Callable[[str], str], material: str, drafted: Sequence[Mapping[str, str]], optional: Sequence[str] = (), form: str = "") -> Dict[int, Dict[str, str]]:
    places: List[Tuple[int, str]] = [(index, field) for index, item in enumerate(drafted) for field, words in item.items() if str(words or "").strip()]
    if not places:
        return {}
    found = unsupported(ask, material, [drafted[index][field] for index, field in places])
    failing = [place for number, place in enumerate(places) if number in found]
    out: Dict[int, Dict[str, str]] = {}
    for index, field in failing:
        if field in optional:
            out.setdefault(index, {})[field] = ""
    needed = [place for place in failing if place[1] not in optional]
    new = written_again(ask, material, [drafted[index][field] for index, field in needed], form)
    still = unsupported(ask, material, list(new.values())) if new else set()
    for place, (number, words) in enumerate(new.items()):
        index, field = needed[number]
        out.setdefault(index, {})[field] = "" if place in still else words
    return out


def unsupported(ask: Callable[[str], str], material: str, sentences: Sequence[str]) -> set:
    """The places of the sentences that say more than ``material`` holds, empty when no reading can be read. Two readings are made side by side and what either finds counts: one
    alone passes over a wrong sentence now and then, and taking out a true one costs little."""
    claims = with_nearest_lines(sentences, material)
    with ThreadPoolExecutor(max_workers=READINGS) as pool:
        readings = [reading for reading in pool.map(lambda _: FailuresNamed().judge(UNSUPPORTED, claims, material, ask), range(READINGS)) if reading]
    if not readings:
        log.warning("%d drafted sentences could not be checked against their material", len(claims))
    found = {place for reading in readings for place, verdict in reading.items() if verdict["fails"]}
    log.info("%d drafted sentences read, %d say more than their material", len(claims), len(found))
    return found


def words_of(text: str) -> frozenset:
    return frozenset(re.findall(r"\w+", text.lower()))


def with_nearest_lines(sentences: Sequence[str], material: str) -> List[str]:
    """Each sentence with the lines of the material that share the most of its rarer words. They only point the reader: the whole material is still the evidence."""
    lines = [(line.strip(), words_of(line)) for line in material.splitlines() if line.strip()]
    seen = Counter(word for _, words in lines for word in words)
    shown = []
    for sentence in sentences:
        scored = sorted(((sum(natural_log(1 + len(lines) / seen[word]) for word in words_of(sentence) & words), line) for line, words in lines), reverse=True)
        shown.append("\n   ".join([sentence, *(f"closest line: {line}" for score, line in scored[:NEAREST] if score > 0)]))
    return shown


def written_again(ask: Callable[[str], str], material: str, sentences: Sequence[str], form: str = "") -> Dict[int, str]:
    """New words for each sentence by its number, in the ``form`` the caller asks of them; one the reply does not hold is left out and stays as drafted."""
    if not sentences:
        return {}
    reply: Any = parse_json(ask(REWRITE.format(rules=UNSUPPORTED, form=form, material=material, drafted="\n".join(f"{n}. {words}" for n, words in enumerate(with_nearest_lines(sentences, material))))))
    fixes = reply.get("fixes") or () if isinstance(reply, Mapping) else ()
    return {fix["index"]: str(fix["words"]).strip() for fix in fixes
            if isinstance(fix, dict) and isinstance(fix.get("index"), int) and 0 <= fix["index"] < len(sentences) and str(fix.get("words") or "").strip()}
