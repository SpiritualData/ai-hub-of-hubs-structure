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
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

log = logging.getLogger("hubofhubs.grounded_draft")

NEAREST = 3
READINGS = 2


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
        readings = [reading for reading in pool.map(lambda _: FailuresNamed().judge(brief_text("grounded_unsupported"), claims, material, ask), range(READINGS)) if reading]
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
        shown.append("\n   ".join([sentence, *(brief_text("grounded_closest_line", {"line": line}) for score, line in scored[:NEAREST] if score > 0)]))
    return shown


def written_again(ask: Callable[[str], str], material: str, sentences: Sequence[str], form: str = "") -> Dict[int, str]:
    """New words for each sentence by its number, in the ``form`` the caller asks of them; one the reply does not hold is left out and stays as drafted."""
    if not sentences:
        return {}
    reply: Any = parse_json(ask(brief_text("grounded_rewrite", {"rules": brief_text("grounded_unsupported"), "form": form, "material": material, "drafted": "\n".join(f"{n}. {words}" for n, words in enumerate(with_nearest_lines(sentences, material)))})))
    fixes = reply.get("fixes") or () if isinstance(reply, Mapping) else ()
    return {fix["index"]: str(fix["words"]).strip() for fix in fixes
            if isinstance(fix, dict) and isinstance(fix.get("index"), int) and 0 <= fix["index"] < len(sentences) and str(fix.get("words") or "").strip()}
