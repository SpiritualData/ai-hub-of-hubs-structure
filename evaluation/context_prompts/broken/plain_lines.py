"""BASELINE: what a first draft of each context prompt's reader would do: take the reply as plain lines (one query per line, comma-separated numbers, the
whole text as the description, the parsed JSON's own ``findings``) with no standard shape. The cases must give it no pass on the standard replies."""
import json


class Arm:
    def __call__(self, kind, args, ask):
        reply = ask("Task: " + str(args.get("task") or args.get("values", {}).get("need", "")))
        if kind in ("queries", "keywords"):
            return [line.strip() for line in reply.splitlines() if line.strip()][: args["count"]]
        if kind == "choose":
            return [int(p) for p in reply.split(",") if p.strip().isdigit()]
        if kind == "describe":
            return reply.strip()
        return (json.loads(reply) if reply.strip().startswith("{") else {}).get("findings")


def build(meter):  # noqa: ARG001
    from context_prompts.score import adapt
    return adapt(Arm, meter)
