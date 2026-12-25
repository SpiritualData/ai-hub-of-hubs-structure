"""Model Judge: the hub's implementation of Measure solution applicability.

For one job (a purpose, and optionally its approach, problems and ideals) and a list of candidate solutions, a model gives each candidate a likelihood that it does the
job as it is or with a parameter, a one-sentence reason, and the parameter that would adapt it: the candidate's own parameters, by the names of its interface, with the
values that would fit the job. The candidate is read through its origin: its purpose and approach, and the problems and ideals connected to it in the intent that created it,
and the judge weighs the problems the job and the candidate share first and then the ideals (the measurement philosophy of the library; no weight is coded). Tags and similar
words are not evidence. The judgement is made through the library's Apply philosophy, inside the interpretive framework the call carries (the caller's, else the project's, else the author's): the job and
candidates are the decision, the reply of the model is the judgement, and the assumptions it applied are recorded with the judge's result under ``__applied__``. The model is the hub's
fast tier on the operator's Claude CLI login (the path of Focus Context's judge), named and recorded with every judgement.

Likelihood is one of the five equally spaced levels of the library's rating scale (0, 0.25, 0.5, 0.75, 1; equal spacing follows from D2 of the Weighing assumptions, and 0.75 is
the library's pass bar), described below in terms of this judgement. A reply that is not the JSON asked for, a level that is not one of the five, or an adapting parameter that
names a parameter the candidate does not have, is not accepted: the candidate is left unjudged (``None``), never guessed. With ``judges`` above one, each judge sees the
candidates in its own order and not the other judges' answers; the judges are then compared by Second reading. Standard library, the hub and ``esoi``. Nothing here is a number
chosen to fit a score."""
from __future__ import annotations

import hashlib
import importlib
import json
import random
import re
import uuid
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation, resolve

from hubofhubs.intelligence.critical_thinking.decision_check.checks import parse_json, run_parallel

LEVELS = (0.0, 0.25, 0.5, 0.75, 1.0)
PASS_BAR = 0.75
REASON_CHARS = 1000     # a bound on a runaway reply only: a reason shown to a person keeps what it says is uncovered, its last part
MEANINGS = (
    (0.0, "No: the candidate serves a different job, and no parameter of it would change that."),
    (0.25, "Slightly: it shares a little with the job, but doing the job would mean writing most of it again."),
    (0.5, "Partly: it does a real part of the job, or the job only with changes beyond its parameters."),
    (0.75, "Sound: it does the job, with a parameter set to fit it if one is named, and what remains is unlikely to matter."),
    (1.0, "Full: it does the job as it is, or with the parameter named, and a person reading both would not write a new solution."),
)
PARAMETER_NAME = re.compile(r"(?:^|, )([a-z][a-z0-9_]*) \(")

PROMPT = """You decide whether an existing solution could already do a job, so that a new solution would not be needed. Use ONLY the job and the candidates below.

The job:
Purpose: {purpose}
{job_fields}
Each candidate is shown with its purpose, its approach, the parameters of its interface (name, then what it sets), and the problems and ideals connected to it in the
intent that created it. Those connections are your main evidence about what the candidate is for: weigh the problems the job and the candidate share first, and then the ideals
they share. Similar words alone are not evidence, and a candidate that merely mentions the job's subject does not do the job.

Candidates:
{candidates}

For every candidate give a likelihood that it does the job, as it is or with one of its own parameters set, chosen from exactly these levels:
{levels}
Give a one-sentence reason that names what the candidate shares with the job's purpose, using the purpose's own words for it, and then what of the purpose it
leaves uncovered. When a parameter of the candidate would adapt it to the job, give adapting_parameter as
"name=value" pairs separated by semicolons, using only the names listed for that candidate and the values that fit the job; otherwise give an empty string.
Your judgement is this JSON object itself: put it, complete, as the value of "judgement" (an object, never a description of your conclusion in prose), with no markdown and no em dashes:
{{"judgements": [{{"candidate": "<the candidate id exactly as given>", "likelihood": <one of the levels>, "reason": "<one sentence>", "adapting_parameter": "<name=value; ... or empty>"}}]}}"""


def short(text: Any, chars: int) -> str:
    text = " ".join(str(text or "").split())
    return text if len(text) <= chars else text[:chars].rsplit(" ", 1)[0] + "..."


def parameter_names(entry: Mapping[str, Any]) -> List[str]:
    """The names of the parameters of a solution's interface, from its parameters cell."""
    return PARAMETER_NAME.findall(str(entry.get("parameters") or ""))


def candidate_block(entry: Mapping[str, Any], by_id: Mapping[str, Mapping[str, Any]]) -> str:
    """One candidate as the judge reads it: its words and the problems and ideals connected to it."""
    problems = [e for e in (by_id.get(r) for r in entry.get("refs") or ()) if e and e.get("kind") == "problem"]
    ideals = [e for e in (by_id.get(r) for r in entry.get("refs") or ()) if e and e.get("kind") == "ideal"]
    names = parameter_names(entry)
    lines = [f"[{entry['id']}] {entry.get('title', '')}",
             f"  Purpose: {short(entry.get('purpose') or entry.get('summary'), 400)}",
             f"  Approach: {short(entry.get('approach'), 300) or 'not recorded'}",
             f"  Parameters: {short(entry.get('parameters'), 400) if names else 'none'}"]
    lines += [f"  Problem: {short(p.get('title'), 90)}: {short(p.get('summary'), 220)}" for p in problems[:4]]
    lines += [f"  Ideal: {short(i.get('title'), 90)}: {short(i.get('summary'), 220)}" for i in ideals[:4]]
    if not problems and not ideals:
        lines.append("  No problem or ideal is recorded for it.")
    return "\n".join(lines)


def order_for(ids: Sequence[str], seed: str) -> List[str]:
    """The candidates in an order of this judge's own, fixed by the seed, so no judge reads them in another's order and a rerun reads them in the same order."""
    rng = random.Random(int(hashlib.sha256(seed.encode("utf-8")).hexdigest()[:12], 16))
    out = list(ids)
    rng.shuffle(out)
    return out


def prompt_for(purpose: str, candidates: Sequence[Mapping[str, Any]], by_id: Mapping[str, Mapping[str, Any]], approach: str = "", problems: str = "", ideals: str = "") -> str:
    given = [f"{label}: {short(text, 500)}" for label, text in (("Approach", approach), ("Problems", problems), ("Ideals", ideals)) if (text or "").strip()]
    return PROMPT.format(purpose=short(purpose, 600), job_fields="\n".join(given) if given else "(only the purpose is given)",
                         candidates="\n\n".join(candidate_block(c, by_id) for c in candidates),
                         levels="\n".join(f"  {value}: {meaning}" for value, meaning in MEANINGS))


def read_reply(text: Any, candidates: Sequence[Mapping[str, Any]]) -> Dict[str, Dict[str, Any]]:
    """``{candidate id: {likelihood, reason, adapting_parameter}}`` for the candidates the reply judged validly; the rest are absent (unjudged)."""
    by_id = {c["id"]: c for c in candidates}
    out: Dict[str, Dict[str, Any]] = {}
    for item in parse_json(text).get("judgements") or ():
        if not isinstance(item, dict) or item.get("candidate") not in by_id or item["candidate"] in out:
            continue
        level = item.get("likelihood")
        if isinstance(level, bool) or not isinstance(level, (int, float)) or float(level) not in LEVELS:
            continue
        adapting = str(item.get("adapting_parameter") or "").strip()
        names = set(parameter_names(by_id[item["candidate"]]))
        pairs = [p.strip() for p in adapting.split(";") if p.strip()]
        if any(p.partition("=")[0].strip() not in names or "=" not in p for p in pairs):
            adapting = ""            # a parameter the candidate does not have is dropped, the likelihood stands
        out[item["candidate"]] = {"likelihood": float(level), "reason": short(item.get("reason"), REASON_CHARS), "adapting_parameter": adapting}
    return out


SOLUTION = "measure-solution-applicability"


class AskProvider:
    """The hub's model call as the provider Apply philosophy asks: the system text and the decision go out as one prompt."""

    def __init__(self, ask: Callable[[str], str]) -> None:
        self.ask = ask

    def answer(self, messages: Sequence[Mapping[str, str]], model: Optional[str] = None, system: Optional[str] = None) -> str:
        user = "\n\n".join(m["content"] for m in messages if m.get("role") == "user")
        return in_its_place(self.ask((f"{system}\n\n---\n\n" if system else "") + user))


def in_its_place(reply: Any) -> Any:
    """The decision asks for a JSON object of its own inside the object Apply philosophy asks for, and a model at times gives the inner one alone. It is the judgement, with no
    assumption named, so it is put where the judgement belongs; every other reply is left as it is."""
    found = parse_json(reply)
    if not isinstance(found, Mapping) or found.get("judgement") or not isinstance(found.get("judgements"), list):
        return reply
    return json.dumps({"judgement": {"judgements": found["judgements"]}, "assumptions_applied": found.get("assumptions_applied") or []}, ensure_ascii=False)


def apply_philosophy(ask: Callable[[str], str], decision: str) -> Dict[str, Any]:
    """The judgement of one decision through Apply philosophy, under the interpretive framework the call carries (``esoi.runtime.implementation_selection.call_context``)."""
    importlib.import_module("esoi.standards.apply_philosophy.interface")     # where the library declares it
    return resolve("apply-philosophy", scope="esoi")(provider=AskProvider(ask)).apply(decision, SOLUTION)


def judge_once(ask: Callable[[str], str], seed: str, purpose: str, candidates: Sequence[Mapping[str, Any]], by_id: Mapping[str, Mapping[str, Any]], approach: str = "",
               problems: str = "", ideals: str = "", attempts: int = 2) -> Dict[str, Dict[str, Any]]:
    """One judge's judgements of the candidates, in the order the seed gives; a candidate the reply did not judge validly is asked once more (``attempts``)."""
    wanted = {c["id"]: c for c in candidates}
    done: Dict[str, Dict[str, Any]] = {}
    for attempt in range(attempts):
        left = [wanted[i] for i in order_for([i for i in wanted if i not in done], seed)]
        if not left:
            break
        prompt = prompt_for(purpose, left, by_id, approach, problems, ideals)
        if attempt:          # a reply that was given but could not be read is kept by its text, so the same text would be answered by the same reply
            prompt += f"\n\nAn earlier reply to this could not be read. Answer in exactly the shape asked. (ask {uuid.uuid4().hex[:8]})"
        try:
            applied = apply_philosophy(ask, prompt)
        except Exception as error:   # noqa: BLE001  a call that fails leaves its candidates unjudged; the caller records it
            done.setdefault("__error__", {"reason": str(error)[:200]})
            continue
        done.update(read_reply(applied["judgement"], left))
        done.setdefault("__applied__", []).extend(a["id"] for a in applied["assumptions_applied"] if a["id"] not in done.get("__applied__", []))
    if all(i in done for i in wanted):
        done.pop("__error__", None)          # a failed call that the next one made good is no failure of the judge
    return done


def measure(asks: Sequence[Callable[[str], str]], job_id: str, purpose: str, candidates: Sequence[Mapping[str, Any]], by_id: Mapping[str, Mapping[str, Any]], approach: str = "",
            problems: str = "", ideals: str = "", width: int = 1) -> List[Dict[str, Dict[str, Any]]]:
    """Measure solution applicability: one result per judge (``judges`` is the number of ``asks``), each ``{candidate id: {likelihood, reason, adapting_parameter}}``; each judge has
    its own order and sees no other judge's answer."""
    jobs = [(lambda a=a, n=n: judge_once(a, f"{job_id}|judge{n}", purpose, candidates, by_id, approach, problems, ideals)) for n, a in enumerate(asks)]
    return run_parallel(jobs, width)


def agreed(results: Sequence[Mapping[str, Mapping[str, Any]]], candidate_id: str) -> Optional[float]:
    """The mean likelihood of the judges that judged the candidate, or ``None`` when none did."""
    found = [r[candidate_id]["likelihood"] for r in results if candidate_id in r and "likelihood" in r[candidate_id]]
    return sum(found) / len(found) if found else None


@implementation("measure-solution-applicability", "model_judge")
class ModelJudge:
    """A model reads the job and each candidate with the problems and ideals it came from, and gives a likelihood, a reason and the adapting parameter."""
    REQUIRES = ()     # the model is the Claude CLI on the operator's login, called only when a caller supplies ``ask``

    def measure(self, asks: Sequence[Callable[[str], str]], job_id: str, purpose: str, candidates: Sequence[Mapping[str, Any]], by_id: Mapping[str, Mapping[str, Any]],
                approach: str = "", problems: str = "", ideals: str = "") -> List[Dict[str, Dict[str, Any]]]:
        return measure(asks, job_id, purpose, candidates, by_id, approach, problems, ideals)
