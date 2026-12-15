"""Building an example set from requests a product already logged: label each logged request with the label that serves it, turn a real request into
neutral wordings that can be declared in public without its content, and plan which labels still need examples. Model calls only through the ``ask``
callable the caller hands in; every function fails closed (no label, no wordings) on a reply it cannot read."""
import json
from collections import Counter
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from hubofhubs.body.example_matching.matching_report import MINIMUM_EXAMPLES

#: The one character no wording may carry (brand rule); a model that slips one in has it replaced by a comma.
EM_DASH = chr(0x2014)

LABEL_PROMPT = """A person made a request to a system. Below are the labels the system uses, each with what it serves. Decide which one label the
request asks for. Most logged requests fit none, and then the label is empty: a request that no label clearly serves, a chat, or an unreadable fragment.

Request: {request}

Labels:
{labels}

Reply with JSON only, no markdown, and use no em dashes: {{"label": "<the name of the one label, or an empty string>", "confidence": <0 to 1>}}"""

WORDING_PROMPT = """Below is one real request a person made to a system that does this: {what}.

Request: {request}

Rewrite it as {count} different wordings. Each wording keeps the form of the request (a question stays a question, a command stays a command, a
fragment stays a fragment), its approximate length and its way of asking (polite, curt, casual). Replace every name, title, place, number and date with
an invented, neutral one, and keep nothing that identifies a person or an organization. Use no em dashes.

Reply with JSON only, no markdown: {{"wordings": ["<wording>", "<wording>"]}}"""


def read_json(raw: Any) -> Dict[str, Any]:
    """The JSON object inside a model reply, or ``{}`` when there is none or it cannot be read."""
    text = str(raw or "")
    try:
        found = json.loads(text[text.find("{"):text.rfind("}") + 1])
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


def label_requests(requests: Sequence[str], labels: Sequence[Mapping[str, Any]], ask: Callable[[str], str],
                   shortlist: Optional[Callable[[str], Sequence[str]]] = None) -> List[Dict[str, Any]]:
    """One model call per request. ``labels`` are ``{"label", "what"}``. With ``shortlist(request)`` (label names, for example the labels of the nearest
    examples) only those labels are shown to the model, never a whole large catalog; without it all are. Returns ``{"request", "label", "confidence"}``;
    the label is ``""`` when none fits, when the model names a label that was not shown, or when its reply cannot be read (it fails closed)."""
    out: List[Dict[str, Any]] = []
    for request in requests:
        shown = list(labels)
        if shortlist is not None:
            try:
                names = {str(name) for name in shortlist(request)}
            except Exception:  # noqa: BLE001 -- a failed shortlist shows nothing rather than the whole catalog
                names = set()
            shown = [label for label in labels if str(label.get("label", "")) in names]
        label, confidence = "", 0.0
        if shown:
            lines = "\n".join(f"- {entry.get('label', '')}: {entry.get('what', '')}" for entry in shown)
            try:
                data = read_json(ask(LABEL_PROMPT.format(request=request, labels=lines)))
                name, confidence = str(data.get("label") or ""), float(data.get("confidence") or 0)
                label = name if any(name == str(entry.get("label", "")) for entry in shown) else ""
            except Exception:  # noqa: BLE001 -- an unread reply labels nothing
                label, confidence = "", 0.0
        out.append({"request": str(request), "label": label, "confidence": confidence if label else 0.0})
    return out


def neutral_wordings(request: str, what: str, ask: Callable[[str], str], count: int = 3) -> List[str]:
    """``count`` neutral rewordings of one real ``request`` for a label that serves ``what``: its form, length and way of asking are kept and every name,
    title, place, number and date is invented, so a real request's phrasing can go into a public declaration without its content. ``[]`` when the reply
    cannot be read."""
    try:
        data = read_json(ask(WORDING_PROMPT.format(request=request, what=what, count=count)))
        wordings = [str(w).strip() for w in data.get("wordings") or () if str(w).strip()]
    except Exception:  # noqa: BLE001 -- an unread reply gives no wordings
        return []
    return [" ".join(w.replace(EM_DASH, ",").replace(" ,", ",").split()) for w in wordings][:max(count, 0)]


def example_plan(labelled: Sequence[Mapping[str, Any]], examples: Sequence[Mapping[str, Any]], minimum: int = MINIMUM_EXAMPLES) -> Dict[str, Any]:
    """The comprehensiveness view. ``labelled`` are ``{"request", "label"}`` (as ``label_requests`` returns; label ``""`` means no label serves it) and
    ``examples`` are ``{"label", "example"}``. Returns ``labels``: per label ``{"label", "requests", "examples", "thin"}`` (how many logged requests it
    serves, how many examples it has, whether it has fewer than ``minimum``), most-requested first, and ``unserved``: the count of requests no label serves."""
    served = Counter(str(row.get("label", "")) for row in labelled if row.get("label"))
    have = Counter(str(example.get("label", "")) for example in examples)
    names = sorted(set(served) | set(have), key=lambda name: (-served[name], name))
    return {"labels": [{"label": name, "requests": served[name], "examples": have[name], "thin": have[name] < minimum} for name in names],
            "unserved": sum(1 for row in labelled if not row.get("label"))}
