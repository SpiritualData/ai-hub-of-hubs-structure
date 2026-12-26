"""The model behind ESOI, which calls none itself: it asks the function a project names, and these two answer through the hub's own way to a model.

``ESOI_ASK_MODEL=hubofhubs.world.model_plumbing.answers_for_esoi:ask`` answers the ``ask_model`` steps of a flow.
``ESOI_CLASSIFIER=hubofhubs.world.model_plumbing.answers_for_esoi:classify`` maps a person's own words to one of the candidates ESOI passes.

Both run on a Claude Code subscription (``ClaudeCliProvider``, which takes any API key out of the call), so no answer costs money and ``PAID`` is false whatever keys are set. A project that wants
another model writes a module with the same two functions over ``ViaVendor`` and sets ``PAID = True`` there where answers cost money: ESOI then asks only after ``--paid-ok``."""
from __future__ import annotations

import json
import subprocess
from typing import Any, Dict, Mapping, Sequence

from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
from hubofhubs.world.model_plumbing.via_vendor import ViaVendor

PAID = False
MODEL, TIMEOUT_SECONDS, DATA_LIMIT = "claude-haiku", 120, 60_000
RULES = "Do not use em dashes anywhere in your answer: use two sentences, a comma, a colon or parentheses. Answer with the text asked for and nothing else."


class NoModelAnswer(RuntimeError):
    """The model did not answer, said in one plain line."""


def answered(prompt: str) -> str:
    from hubofhubs.intelligence.critical_thinking.response_quality.em_dash_free import remove_em_dashes
    try:
        caller = ClaudeCliProvider(timeout_seconds=TIMEOUT_SECONDS)
        caller.retry_within_seconds = TIMEOUT_SECONDS      # the limit is for the whole answer, tries included
        said = ViaVendor(caller, None, tiers={MODEL: MODEL}).ask(prompt, MODEL)
    except subprocess.TimeoutExpired as error:
        raise NoModelAnswer(f"the model did not answer within {TIMEOUT_SECONDS} seconds; answer the step as a person, or try again") from error
    except FileNotFoundError as error:
        raise NoModelAnswer("the `claude` command is not installed or not on PATH; install Claude Code, or answer the step as a person") from error
    except Exception as error:
        raise NoModelAnswer(f"the model did not answer: {' '.join(str(error).split())[:200]}") from error
    return remove_em_dashes(said.strip())


def ask(prompt: str, data: Any = None) -> str:
    """The answer to one ``ask_model`` step: its prompt, then its data as JSON."""
    return answered(f"{prompt}\n\nData (JSON):\n{json.dumps(data, ensure_ascii=False, default=str)[:DATA_LIMIT]}\n\n{RULES}")


def classify(text: str, candidates: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    """``{"choice": id}`` of the candidate the words mean, or ``{"choice": None}``: only an id from the list counts, never a guess at what the model meant."""
    given = [one for one in candidates if isinstance(one, Mapping) and one.get("id")]
    if not given:
        return {"choice": None}
    listed = "\n".join(f"- {one['id']}: {one.get('name', '')} ({str(one.get('purpose', ''))[:100]})" for one in given)
    said = answered(f"A person said: {text!r}\n\nWhich one of these do they mean?\n{listed}\n\nAnswer with exactly one id from the list, or the word none. {RULES}").strip("`'\". \n").lower()
    return {"choice": next((str(one["id"]) for one in given if str(one["id"]).lower() == said), None)}
