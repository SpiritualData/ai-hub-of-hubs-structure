"""Steps 2 and 3, show and compare: repeats out, then each option against the strongest others, by small separate questions and code that checks, orders and counts.

Every list is ordered by the options' own words before it is shown, and each pair is put both ways round: a win counts only when both orders name the same one, so neither the order
the options arrived in nor the model's liking for a place decides."""
import dataclasses
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from threading import BoundedSemaphore
from typing import Any, Callable, Dict, FrozenSet, List, Mapping, Sequence, Tuple

from hubofhubs.consciousness.judgment_calls.next_focus.types import Option
from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json

MapAsk = Callable[[Sequence[str]], List[str]]
Results = Mapping[FrozenSet[str], str]      # each comparison made, with the id of the winner or ""
WIDTH = 24        # calls in flight at once: the questions are small and independent; a host whose model path allows fewer sets its own or queues them
TOP = 4      # how many of the strongest are all compared with each other
GROUPS = ("do it", "remove the need", "get help", "try small or learn first", "change the surroundings", "wait or stop", "put the plan in order")

SAME_PROMPT = """These are things a person could do next:
{lines}

Which of them are the same action, so that doing one is doing the other? A different way of reaching the same result is NOT the same action.
Reply with JSON only: {{"same": [[<number>, <number>], ...]}} with an empty list when none are."""

PAIR_SAME_PROMPT = """First: {a}
Second: {b}

Would a person who did the first have done the second too (the same action in other words)? A different way of reaching the same result is not the same.
Reply with JSON only: {{"same": true or false}}"""

APPRAISE_PROMPT = """{context}

One thing they could do next: {text}

Reply with JSON only:
{{"can_do_now": <false only when something written above makes it impossible or ruled out for them now>,
"helps": <0 to 4: how much doing this now would move them toward what they want, given what gets in their way; 0 not at all, 2 somewhat, 4 it deals with the main thing>,
"group": "<one of: {groups}>"}}"""

ASSUMES_PROMPT = """{context}

A suggestion: {text}

Does it only work if something that is NOT written above is true about where they live or what they have access to (a particular service, online account, shop, device, rule or willing person that may well not exist for them)? Ordinary things anyone has do not count.
Reply with JSON only: {{"needs": "<that thing in a few words, or empty when it needs nothing of the kind>"}}"""

DUEL_PROMPT = """{context}

They will do one thing next. Compare these two, for this person in this situation.
1. {one}
2. {two}

How to weigh them:
- What closes comes first: a step with a long wait, a booking that needs a slot, or a date or person that will soon be gone, before one that can be done any time later.
- Doing the real thing now beats a token version, a test or a preparation of it, when the real thing can be done now.
- A sure step that deals with what gets in their way beats a clever shortcut that may not work or may not be possible.
- Finding something out comes before changing things that affect other people on a guess.

Reply with JSON only, in this order: {{"because": "<one short sentence: what is lost by doing the other one first>", "better": <1 or 2, or 0 when neither is better>}}"""


@dataclass(frozen=True)
class Ranking:
    """The options best first, and every comparison made."""
    options: Tuple[Option, ...]
    results: Results


def parallel(ask: Callable[[str], str], width: int = WIDTH) -> MapAsk:
    """A model call over many prompts at once, replies in the order of the prompts. ``width`` bounds the calls in flight, also when two steps ask at the same time."""
    places = BoundedSemaphore(max(1, width))

    def one(prompt: str) -> str:
        with places:
            return ask(prompt) or ""

    def map_ask(prompts: Sequence[str]) -> List[str]:
        if width <= 1 or len(prompts) <= 1:
            return [one(p) for p in prompts]
        with ThreadPoolExecutor(max_workers=width) as pool:
            return list(pool.map(one, prompts))
    return map_ask


def proposed_repeats(options: Sequence[Option], map_ask: MapAsk) -> List[Tuple[str, str]]:
    """Pairs of ids one question over the numbered lines takes for the same, the one to keep first."""
    shown = sorted(options, key=lambda o: o.id)
    said = parse_json(map_ask([SAME_PROMPT.format(lines="\n".join(f"{n}. {o.text}" for n, o in enumerate(shown, 1)))])[0]).get("same")
    rank = {o.id: n for n, o in enumerate(options)}
    pairs = set()
    for row in said if isinstance(said, list) else []:
        numbers = sorted({n for n in row if isinstance(n, int) and not isinstance(n, bool) and 1 <= n <= len(shown)}) if isinstance(row, list) else []
        pairs |= {tuple(sorted((shown[numbers[0] - 1].id, shown[other - 1].id), key=rank.get)) for other in numbers[1:]}
    return sorted(pairs, key=lambda p: (rank[p[0]], rank[p[1]]))


def deduplicated(options: Sequence[Option], map_ask: MapAsk) -> Tuple[Option, ...]:
    """One of each action: each proposed pair is checked alone. The one kept is the first given, which puts what is held before what was thought up; what is held is never left out."""
    if len(options) < 2:
        return tuple(options)
    pairs = proposed_repeats(options, map_ask)
    text = {o.id: o.text for o in options}
    fresh = {o.id for o in options if o.new}
    pairs = [p for p in pairs if p[1] in fresh]
    replies = map_ask([PAIR_SAME_PROMPT.format(a=text[min(p)], b=text[max(p)]) for p in pairs])
    repeats = {drop for (_, drop), reply in zip(pairs, replies) if parse_json(reply).get("same") is True}
    return tuple(o for o in options if o.id not in repeats)


def judged(option: Option, reply: str) -> Option:
    """An option with what a reply says of it by itself; an unread reply leaves it possible and in the middle."""
    said = parse_json(reply)
    helps = said.get("helps")
    return dataclasses.replace(option, can=said.get("can_do_now") is not False, helps=helps if isinstance(helps, int) and not isinstance(helps, bool) and 0 <= helps <= 4 else 2,
                               group=said.get("group") if said.get("group") in GROUPS else GROUPS[0])


def appraised(context: str, options: Sequence[Option], map_ask: MapAsk) -> Tuple[Option, ...]:
    """Each option judged by itself."""
    replies = map_ask([APPRAISE_PROMPT.format(context=context, text=o.text, groups=", ".join(GROUPS)) for o in options])
    return tuple(judged(o, reply) for o, reply in zip(options, replies))


def assumptions(context: str, options: Sequence[Option], map_ask: MapAsk) -> Tuple[Option, ...]:
    """What each option AI thought of or found takes for granted, asked one at a time; what the person or their plan holds is theirs and is not questioned."""
    doubted = [o for o in options if o.new]
    replies = map_ask([ASSUMES_PROMPT.format(context=context, text=o.text) for o in doubted])
    needs = {o.id: str(parse_json(reply).get("needs") or "").strip() for o, reply in zip(doubted, replies)}
    return tuple(dataclasses.replace(o, assumes="" if needs.get(o.id, "").casefold() in ("none", "nothing", "empty") else needs.get(o.id, "")) for o in options)


def duels(context: str, pairs: Sequence[Tuple[Option, Option]], map_ask: MapAsk) -> List[str]:
    """The id of the better of each pair, or "" when the two orders do not name the same one."""
    pairs = [tuple(sorted(p, key=lambda o: o.id)) for p in pairs]
    replies = map_ask([DUEL_PROMPT.format(context=context, one=x.text, two=y.text) for a, b in pairs for x, y in ((a, b), (b, a))])
    out = []
    for n, (a, b) in enumerate(pairs):
        forward, back = parse_json(replies[2 * n]).get("better"), parse_json(replies[2 * n + 1]).get("better")
        out.append(a.id if (forward, back) == (1, 2) else b.id if (forward, back) == (2, 1) else "")
    return out


def played(context: str, pairs: Sequence[Tuple[Option, Option]], results: Results, map_ask: MapAsk) -> Results:
    """The results with these pairs compared too, each only once."""
    fresh = {frozenset((a.id, b.id)): (a, b) for a, b in pairs if a.id != b.id and frozenset((a.id, b.id)) not in results}
    return {**results, **dict(zip(fresh, duels(context, list(fresh.values()), map_ask)))}


def strength(one: Option) -> Tuple[Any, ...]:
    """The order by each option's own judging."""
    return (not one.can, bool(one.assumes), -one.helps, one.id)


def points(one: Option, among: Sequence[Option], results: Results) -> float:
    """Comparisons won among these, a tie counting half."""
    got = [results.get(frozenset((one.id, other.id))) for other in among if other.id != one.id]
    return sum(1.0 if winner == one.id else 0.5 if winner == "" else 0.0 for winner in got if winner is not None)


def in_order(among: Sequence[Option], results: Results) -> Tuple[Option, ...]:
    """What can be done and takes nothing unsaid for granted first, then by comparisons won; of two that won as many, what is held before what was thought up; then its own judging."""
    scored = [dataclasses.replace(o, points=points(o, among, results)) for o in among]
    return tuple(sorted(scored, key=lambda o: (not o.can, bool(o.assumes), -o.points, o.new, strength(o))))


def ranked(context: str, options: Sequence[Option], map_ask: MapAsk) -> Ranking:
    """The strongest few are all compared with each other; every other option is compared with the one that leads, and one that beats it joins them."""
    rows = sorted(options, key=strength)
    top, rest = rows[:TOP], rows[TOP:]
    results = played(context, [(a, b) for n, a in enumerate(top) for b in top[n + 1:]], {}, map_ask)
    if rest:
        leader = in_order(top, results)[0]
        results = played(context, [(leader, other) for other in rest], results, map_ask)
        winners = sorted((o for o in rest if o.can and not o.assumes and results.get(frozenset((leader.id, o.id))) == o.id), key=strength)[:TOP]
        results = played(context, [(a, b) for a in winners for b in [*top, *winners]], results, map_ask)
        top, rest = [*top, *winners], [o for o in rest if o.id not in {w.id for w in winners}]
    return Ranking((*in_order(top, results), *rest), results)
