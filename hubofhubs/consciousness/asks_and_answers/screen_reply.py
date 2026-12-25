"""The prompt of a reply to what is held, the solutions the model is shown, and the look for a solution that is here already before a line is written as new."""
import json
from typing import Any, Callable, Dict, Mapping

from hubofhubs.consciousness.asks_and_answers.held import State
from hubofhubs.consciousness.asks_and_answers.open_words import Unusable, json_object
from hubofhubs.consciousness.asks_and_answers.quoting import words_of
from hubofhubs.intelligence.subconscious.relevant_solutions.records_index import RecordsIndex
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

SHOWN_SOLUTIONS = 12      # above this many, the finder picks the ones the model is shown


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
    reply = ask(brief_text("screen_reply_reused", {"lines": json.dumps(listed, ensure_ascii=False), "solutions": json.dumps(shown, ensure_ascii=False)}))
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
        return brief_text("screen_reply_task_answer")
    if line and kind == "carry-out":
        return brief_text("screen_reply_task_carry", {"line": line})
    if line and kind == "look-back":
        return brief_text("screen_reply_task_look", {"line": line})
    if screen:
        return brief_text("screen_reply_task_screen")
    return brief_text("screen_reply_task_open")


def prompt(state: State, words: str, screen: str, solutions: Mapping[str, Any], kind: str = "", handed: str = "") -> str:
    """The prompt of one reading, from the instructions and the form ``esoi answer`` gives."""
    data = state.data
    parts = [task_of(state, screen, kind, handed), "\n".join(data.get("how") or []), brief_text("screen_reply_rules")]
    parts += [brief_text("screen_reply_screen", {"screen": screen})] if screen else []
    if data.get("understood"):
        parts.append(brief_text("screen_reply_held", {"held": json.dumps([compact(i) for i in state.understood if "seen" in i], ensure_ascii=False)}))
    parts.append(brief_text("screen_reply_open", {"open": json.dumps([compact(i) for i in state.open], ensure_ascii=False)}))
    if solutions:
        parts.append(brief_text("screen_reply_solutions", {"solutions": json.dumps(solutions, ensure_ascii=False)}))
    parts.append(brief_text("screen_reply_form", {"form": json.dumps(data.get("answer_with") or {}, ensure_ascii=False)}))
    if data.get("said"):
        parts.append(brief_text("screen_reply_said", {"said": "\n".join(f"\"{s}\"" for s in data["said"][-5:])}))
    parts.append(brief_text("screen_reply_now", {"words": words}))
    return "\n\n".join(parts)
