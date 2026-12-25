"""The prompt of a reply to what is held, the solutions the model is shown, and the look for a solution that is here already before a line is written as new."""
import json
from typing import Any, Callable, Dict, Mapping

from hubofhubs.consciousness.asks_and_answers.held import State
from hubofhubs.consciousness.asks_and_answers.open_words import Unusable, json_object
from hubofhubs.consciousness.asks_and_answers.quoting import words_of
from hubofhubs.intelligence.subconscious.relevant_solutions.records_index import RecordsIndex

SHOWN_SOLUTIONS = 12      # above this many, the finder picks the ones the model is shown
RULES = (
    "Rules that are checked by the program, and what breaks them is thrown away:",
    "- Every \"words\" and \"certainty_words\" is copied exactly, letter for letter, from what the person said. Never quote the screen or your own wording.",
    "- Do not write \"said\": the program adds their words.",
    "- \"about\" is one of: intent, problem, ideal, solution, measure, way, outcome, knowledge, or the number, letter or id of something that is listed below. Answer nothing else.",
    "- Add \"keep\" only when their words say yes to what was shown, and then add \"keep_words\": the words that say yes. Add \"cut\" only when their words say to drop something, and then add \"cut_words\": the words that say so. An answer is not a yes. What they do not mention is left alone.",
    "- \"change\": true only when their words say they changed their mind about an earlier answer or name its number, and then add \"change_words\": the words that say so. Two different sayings without that are both given as they are.",
    "- Something they say that differs from what is held (another time, place, amount or name) is the new value: give it about that line or id, with the parameter or field, never only as an outcome or as knowledge.",
    "- When their words say why they chose an answer (\"by 11, because I get up at 7\"), the answer is what they chose (\"by 11\") and add \"reason\": the words that say why, copied. Without such words leave \"reason\" out.",
    "- Add \"choice\": {\"was\": \"wrong\", \"reached\" or \"again\", \"why\": their words} only when their words say that what was chosen was the wrong thing, is reached, or is to be chosen again.",
    "- Another thing that could be done, beside what is held, goes in \"options\": [{\"answer\": the thing, \"words\": their words that name it}]. It changes no line that is held.",
    "Reply with one JSON object only: {\"answers\": [...], \"options\": [...], \"keep\": ..., \"keep_words\": ..., \"cut\": [...], \"cut_words\": ...}. Leave out what does not apply.")


def solutions_for(queue: Any, words: str, state: State) -> Dict[str, Any]:
    """The solutions the model is shown: all of a few, else the ones the finder says these words concern, with those the intent applies."""
    here = dict(state.data.get("solutions_here") or {})
    if len(here) <= SHOWN_SOLUTIONS:
        return here
    try:
        found = (queue.finder or RecordsIndex()).relevant(words, queue.folder or ".", limit=SHOWN_SOLUTIONS)["solutions"]
    except Exception:  # noqa: BLE001 -- a finder that cannot read the records leaves the first ones
        found = []
    ids = [str(f["solution_id"]).rpartition("/")[2] for f in found]
    ranked = sorted((k for k in here if k.rpartition("/")[2] in ids), key=lambda k: ids.index(k.rpartition("/")[2]))
    return {k: here[k] for k in [*ranked, *(k for k in here if k not in ranked)][:SHOWN_SOLUTIONS]}


def reused(queue: Any, file: Mapping[str, Any], state: State, ask: Callable[[str], str]) -> Mapping[str, Any]:
    """The file with each line described as new named by a solution that is here, where one reading says it does the same job; an unusable reading leaves the lines as they are."""
    here = dict(state.data.get("solutions_here") or {})
    lines = [a for a in file.get("answers") or [] if a.get("about") == "solution" and isinstance(a.get("new"), Mapping)]
    if not here or not lines:
        return file
    listed, shown = [], {}
    for n, line in enumerate(lines, 1):
        shown.update(solutions_for(queue, f"{line.get('answer')} {line['new'].get('purpose', '')}", state))
        values = {k: v.get("answer") if isinstance(v, Mapping) else v for k, v in (line.get("values") or {}).items()}
        listed.append({"n": n, "line": line.get("answer"), "would be for": line["new"].get("purpose"), "values": values})
    reply = ask("\n".join((
        "Each line below was about to be written as a new solution. A solution that is already here is used again when it does the same job, with other values for its parameters.",
        "LINES:", json.dumps(listed, ensure_ascii=False), "SOLUTIONS HERE:", json.dumps(shown, ensure_ascii=False), "",
        "For each line that one of these solutions can do, give the line's n, the solution's key, and the line's values under that solution's parameter names. Leave out a line none of them can do.",
        "Reply with one JSON object only: {\"same\": [{\"n\": 1, \"solution\": key, \"values\": {parameter: value}}]}")))
    try:
        found = json_object(reply).get("same") or []
    except Unusable:
        return file
    same: Dict[str, Dict[str, Any]] = {}
    for one in found if isinstance(found, list) else []:
        n, key = (one.get("n"), one.get("solution")) if isinstance(one, Mapping) else (None, None)
        if not isinstance(n, int) or not 0 < n <= len(lines) or key not in shown:
            continue
        line, takes = lines[n - 1], shown[key].get("parameters")
        old = list((line.get("values") or {}).values())
        values = {}
        for name, value in (one.get("values") or {}).items() if isinstance(one.get("values"), Mapping) else ():
            match = next((v for v in old if words_of(v.get("answer") if isinstance(v, Mapping) else v) == words_of(value)), None)
            if match is not None and (not isinstance(takes, Mapping) or name in takes):      # only a value the line had, under a parameter the solution takes
                values[name] = match
        same[line.get("answer")] = {**{k: v for k, v in line.items() if k != "new"}, "solution": key, "values": values}
    answers = [same.get(a.get("answer"), a) if a.get("about") == "solution" else a for a in file.get("answers") or []
               if not (a.get("about") in ("measure", "way") and a.get("for") in same)]      # its measure and its ways are the solution's own already
    return {**file, "answers": answers}


def compact(item: Mapping[str, Any]) -> Dict[str, Any]:
    """One item as the model is shown it."""
    field = item["field"]
    out = {"number": item.get("number"), "letter": item.get("letter"), "id": item.get("applied_as") or field.get("id"), "field": field.get("part") or field.get("field"),
           "of": field.get("type"), "is": item.get("label"), "answer": item.get("value"), "asks": item.get("question"), "options": item.get("options"),
           "seen by them": item.get("seen")}
    return {k: v for k, v in out.items() if v not in (None, "", [])}


def task_of(state: State, screen: str, kind: str, handed: str) -> str:
    """What this reply is asked to be read as."""
    line = next((letter for letter, ident in state.letters.items() if ident == handed), "")
    if kind == "answer-application-question":
        return ("A person was asked the numbered questions on the screen below and says something. Every question their words answer is one answer {\"about\": its number, \"answer\": the value, "
                "\"origin\": \"stated\", \"words\": their words}, also when they said the same about another line before. Answers about what else is open are taken too.")
    if line and kind == "carry-out":
        return (f"A person was handed line {line} on the screen below to do, and says something. Only when they say they did it or tried it, how it went is one answer {{\"about\": \"outcome\", \"for\": \"{line}\", "
                "\"answer\": \"pass\" or \"fail\", \"origin\": \"stated\", \"words\": their words}. Answers about what is open are taken too.")
    if line and kind == "look-back":
        return (f"What line {line} says did not work, and the person says what should change. Another way of doing the same thing (\"next time ...\") is {{\"about\": \"way\", \"for\": \"{line}\"}}; something worth "
                f"knowing is {{\"about\": \"knowledge\", \"for\": \"{line}\"}}; another value is {{\"about\": \"{line}\", \"field\": the parameter}}. Add a new solution line only for a different thing to do.")
    if screen:
        return "A person replies to the screen below. Take their reply apart into answers, keep and cut."
    return ("A person says something more about what they want. Give back everything their words state or imply about everything that is open or held. For each new thing to do, give its line "
            "and its values.")


def prompt(state: State, words: str, screen: str, solutions: Mapping[str, Any], kind: str = "", handed: str = "") -> str:
    """The prompt of one reading, from the instructions and the form ``esoi answer`` gives."""
    data = state.data
    parts = [task_of(state, screen, kind, handed), "\n".join(data.get("how") or []), "\n".join(RULES)]
    parts += [f"THE SCREEN THEY ARE ANSWERING:\n{screen}"] if screen else []
    if data.get("understood"):
        parts.append("HELD SO FAR:\n" + json.dumps([compact(i) for i in state.understood if "seen" in i], ensure_ascii=False))
    parts.append("OPEN:\n" + json.dumps([compact(i) for i in state.open], ensure_ascii=False))
    if solutions:
        parts.append("SOLUTIONS THAT ARE HERE ALREADY. When one of them does a line's job, give \"solution\": its key, with \"values\" for its parameters, and no \"new\":\n" + json.dumps(solutions, ensure_ascii=False))
    parts.append("THE FORM of one answer of each sort:\n" + json.dumps(data.get("answer_with") or {}, ensure_ascii=False))
    if data.get("said"):
        parts.append("WHAT THEY SAID BEFORE:\n" + "\n".join(f"\"{s}\"" for s in data["said"][-5:]))
    parts.append(f"WHAT THEY SAY NOW:\n\"{words}\"")
    return "\n\n".join(parts)
