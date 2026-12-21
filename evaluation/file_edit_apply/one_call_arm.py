"""Shared body of the one-call format arms: build the prompt, one model call, apply, one retry with the failure shown."""
from pathlib import Path

from file_edit_apply import one_call
from file_edit_goals.score import claude_provider, tier_of


def make(meter, tier, system, apply):
    tier = tier_of(tier)
    provider, model = claude_provider(meter, tier)

    def run(kind, args):
        path = Path(args["root"]) / args.get("name", "solution.py")
        original = path.read_text(encoding="utf-8")
        prompt, failure = one_call.user_prompt(args["goal"], args.get("name", "solution.py"), original), None
        for _ in range(2):
            reply = provider.answer([{"role": "user", "content": prompt + (f"\n\nYOUR PREVIOUS REPLY DID NOT APPLY: {failure}\nReply again in the same format." if failure else "")}],
                                    model=model, system=system) or ""
            new, failure = apply(original, reply)
            if failure is None:
                path.write_text(new, encoding="utf-8")
                return type("R", (), dict(error=None))()
        return type("R", (), dict(error=failure))()
    return run
