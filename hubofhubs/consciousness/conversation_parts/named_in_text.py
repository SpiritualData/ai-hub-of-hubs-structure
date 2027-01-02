"""Whom the words of a message name: written mentions ("@Ann", "@Ann (AI)", "@Ann's AI") and the AIs its opening calls ("Ann's AI and Nova, ..."). A client that sends no ids with a mention
is read the same as one that does. A full name goes before a first name, and a name a person bears is the person's. Standard library only."""
import re
from typing import Iterable, List, Tuple

from hubofhubs.consciousness.conversation_parts.naming import names_of
from hubofhubs.consciousness.conversation_parts.participants import Conversation, Participant

GREETING = r"(?:(?i:hey|hi|hello|ok|okay|yo|dear|thanks|thank you)[\s,]+)"
NOT_TALKED_ABOUT = r"(?!\s+(?i:is|are|was|were|has|have|had|said|says|told|gave|wrote|thinks|thought|suggested|answered|replied|got|did\s+not|didn['\u2019]t)(?!\w))"      # "AI is changing work" is about AI, not to it
WORD_ENDS = r"(?![\w'\u2019-])"
THEIR_AI = r"['\u2019]?[sS]\s+(?i:AI)" + WORD_ENDS
ANY_AI = re.compile(r"(?<![\w'\u2019])(?:AIs?|(?i:(?:the|both|all|any|either|two|you)\s+ais?)|(?i:ais))" + WORD_ENDS)     # bare "ai" is a word in other languages
BETWEEN = re.compile(r"\s*(?:,\s*(?:and|&)\s+|,\s*|\s(?:and|&)\s+)", re.IGNORECASE)
Group = Tuple[Participant, ...]                                        # those one name can mean: one, or several who share it


def either(names: Iterable[str]) -> str:
    return "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))


def first_names(one: Participant) -> Tuple[str, ...]:
    return tuple(dict.fromkeys(name.split()[0] for name in names_of(one)))


def names_with_person(conversation: Conversation, one: Participant) -> Tuple[str, ...]:
    """The names an AI can be called "<name>'s AI" by: its own and those of the person it acts for."""
    person = conversation.human(one.acts_for)
    return names_of(one) + (names_of(person) if person else ())


def bears(name: str, names: Iterable[str]) -> bool:
    return " ".join(name.lower().split()) in {n.lower() for n in names}


def ais_named(conversation: Conversation, name: str) -> Group:
    """The AIs a name means where the words say that an AI is meant: by a full name, else by a first name."""
    full = tuple(one for one in conversation.ais if bears(name, names_with_person(conversation, one)))
    return full or tuple(one for one in conversation.ais if bears(name, (n.split()[0] for n in names_with_person(conversation, one))))


def written_mentions(conversation: Conversation, text: str) -> List[Group]:
    """Each "@name" of the text as those it can mean, in order. An "@" inside a word is an address and names nobody."""
    everyone = conversation.humans + conversation.ais
    found: List[Group] = []
    for at in re.finditer(r"(?<![\w@])@", text):
        rest = text[at.end():]
        labelled = re.match(r"\s*([^@\n]{1,80}?)\s*(?:\(AI\)|" + THEIR_AI + ")", rest, re.IGNORECASE)
        group = ais_named(conversation, labelled.group(1)) if labelled else ()
        for bearing in (names_of, first_names):
            said = None if group else re.match(rf"(?i:{either(n for one in everyone for n in bearing(one)) or '(?!)'})(?!\w)", rest)
            if said:
                humans = tuple(one for one in conversation.humans if bears(said.group(), bearing(one)))
                group = humans or tuple(one for one in conversation.ais if bears(said.group(), bearing(one)))
        if group and group not in found:
            found.append(group)
    return found


def called_in_opening(conversation: Conversation, text: str) -> List[Group]:
    """The AIs the opening of the text calls, one group for each name, in order: "<name>'s AI" by a full or first name, and an AI by a name of its own that no person here bears."""
    people = [n for one in conversation.humans for n in names_of(one) + first_names(one)]
    possessive = [n for one in conversation.ais for n in names_with_person(conversation, one)]
    own = [n for one in conversation.ais for n in names_of(one) if not bears(n, people)]
    forms = [rf"@?(?P<whole>(?i:{either(possessive)}))(?:(?:['\u2019][sS]\s+(?i:AI)|\s+AI){WORD_ENDS}|\s*\((?i:AI)\))"] if possessive else []
    forms += [rf"@?(?P<first>(?i:{either(n.split()[0] for n in possessive)})){THEIR_AI}"] if possessive else []
    forms += [rf"(?P<own>(?i:{either(own)})){WORD_ENDS}"] if own else []
    if not forms:
        return []
    one_call = re.compile("|".join(forms))
    greeting = re.match(rf"\s*{GREETING}", text)
    at = greeting.end() if greeting else len(text) - len(text.lstrip())
    calls: List[Tuple[Group, int, bool, bool]] = []                     # whom, where the name ends, whether by a name of its own, and whether "and" joins it to the one before
    joined = False
    while True:
        said = one_call.match(text, at)
        if not said:
            break
        name = said.group("own") if own and said.group("own") else ""
        group = tuple(one for one in conversation.ais if bears(name, names_of(one))) if name else ais_named(conversation, said.group("whole") or said.group("first"))
        calls.append((group, said.end(), bool(name), joined))
        between = BETWEEN.match(text, said.end())
        if not between:
            break
        at, joined = between.end(), between.group().strip() != ","
    while calls:
        _, end, by_own_name, joined = calls[-1]
        talked_about = not re.match(NOT_TALKED_ABOUT, text[end:])
        if not talked_about and (not by_own_name or greeting or re.match(r"\s*[,:]", text[end:])):      # a bare name is a call only after a greeting or before a comma
            break
        calls.pop()
        while talked_about and joined and calls:                        # "Ann's AI and Ben's AI are slow" is about both
            joined = calls.pop()[3]
    if len(calls) == 1 and calls[0][2] and len(conversation.humans) < 2:      # a person alone is answered anyway
        return []
    return list(dict.fromkeys(group for group, *_ in calls))


def named_anywhere(conversation: Conversation, text: str) -> Group:
    """The AIs the text names in any way, as in "can Ann's AI tell us?": all of them where it speaks of AIs in general. Naming is not yet asking, so whether it is said to them takes judgement."""
    people = [n for one in conversation.humans for n in names_of(one) + first_names(one)]
    found = []
    for one in conversation.ais:
        whole = names_with_person(conversation, one)
        own = [n for n in names_of(one) if not bears(n, people)]
        forms = [rf"(?i:{either(whole + tuple(n.split()[0] for n in whole))}){THEIR_AI}"] if whole else []
        forms += [rf"(?i:{either(own)}){WORD_ENDS}"] if own else []
        if forms and re.search(rf"(?<!\w)(?:{'|'.join(forms)})", text):
            found.append(one)
    return tuple(found) or (conversation.ais if ANY_AI.search(text) else ())
