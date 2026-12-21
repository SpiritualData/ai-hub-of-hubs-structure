"""ALTERNATIVE: Claude Code's own Read and Edit tools, as the model was trained to use them: one headless ``claude -p`` agent session in the case's folder, allowed only
Read and Edit (the Edit tool replaces one exact, unique ``old_string`` with ``new_string``), on the operator's subscription login (no key). The model is the
tier's model, as for ``fast_edit``. The cost and tokens are the CLI's own envelope, summed over the session's turns."""
import json
import os
import subprocess

from file_edit_goals.score import claude_provider, tier_of

PAID = True
ALTERNATIVE = True
MAX_TURNS = 10


def build(meter, tier=None):
    tier = tier_of(tier)
    _, model = claude_provider(meter, tier)
    environment = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}

    def run(kind, args):
        meter.record()
        cmd = ["claude", "-p", "--output-format", "json", "--model", model, "--tools", "Read,Edit", "--allowed-tools", "Read,Edit",
               "--permission-mode", "acceptEdits", "--max-turns", str(MAX_TURNS)]
        done = subprocess.run(cmd, input=args["goal"], cwd=args["root"], env=environment, capture_output=True, text=True, timeout=300)
        try:
            envelope = json.loads(done.stdout)
        except ValueError:
            return type("R", (), dict(error=f"no envelope: {(done.stderr or done.stdout)[:100]}"))()
        usage = envelope.get("usage") or {}
        meter.tokens_in += sum(int(usage.get(k) or 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        meter.tokens_out += int(usage.get("output_tokens") or 0)
        meter.cost_usd += float(envelope.get("total_cost_usd") or 0.0)
        return type("R", (), dict(error=None if not envelope.get("is_error") else str(envelope.get("result"))[:100]))()
    return run
