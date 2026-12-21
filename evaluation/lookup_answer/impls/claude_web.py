"""ALTERNATIVE: the Claude Code login's own web tools: one headless ``claude -p`` call allowed only WebSearch and WebFetch (the hub's ``claude_login`` search arm, with the page
reading left to the same session), no key. The model is the tier's model (fast by default)."""
import json
import os
import subprocess

from file_edit_goals.score import claude_provider, tier_of
from lookup_answer.score import QUESTION_PROMPT, parse_reply

PAID = True
ALTERNATIVE = True


def build(meter, tier=None):
    tier = tier_of(tier)
    _, model = claude_provider(meter, tier)
    environment = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}

    def run(kind, args):
        meter.record()
        cmd = ["claude", "-p", "--output-format", "json", "--model", model, "--tools", "WebSearch,WebFetch", "--allowed-tools", "WebSearch,WebFetch", "--max-turns", "12"]
        done = subprocess.run(cmd, input=QUESTION_PROMPT.format(question=args["question"]), env=environment, capture_output=True, text=True, timeout=400, cwd="/tmp")
        try:
            envelope = json.loads(done.stdout)
        except ValueError:
            return "", []
        usage = envelope.get("usage") or {}
        meter.tokens_in += sum(int(usage.get(k) or 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        meter.tokens_out += int(usage.get("output_tokens") or 0)
        meter.cost_usd += float(envelope.get("total_cost_usd") or 0.0)
        return parse_reply(str(envelope.get("result") or ""))
    return run
