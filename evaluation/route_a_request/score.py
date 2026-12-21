"""Scores a Route a Request arm: for a request (and the view the Mind already has), does the arm say the route the case expects (information, act, draft or clarify)?

One number: the share of requests routed correctly, with the share per route beside it. The model-free arms make no call: ``majority_floor`` and ``plan_derived`` over the hub's rule
Planner. The single classifier asks the ``cheap`` tier through Model Plumbing on the claude program's login (the tier chooser picks the model; this file names none) and runs only when
asked with ``--max-calls``. ``thinking`` is the thinking cap of that call, 0 unless a run says otherwise: a closed-list choice is paid for by its output tokens."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offline import judge  # noqa: E402


class Plumbing:
    """Model Plumbing for this component: one question at the cheap tier, each call of the caller counted by the meter."""

    def __init__(self, meter, thinking=0):
        import hubofhubs.api as hub
        from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
        caller = meter.wrap(ClaudeCliProvider(haiku_thinking_tokens=thinking), ("answer",))
        self.hub, self.options = hub, {"call-a-vendors-model": {"primary": caller}}

    def ask(self, prompt, tier=""):
        return self.hub.run("send-model-calls-through-one-path", {"prompt": prompt, "tier": tier or "cheap"}, options=self.options)


def adapt(implementation, meter, thinking=0):
    import inspect
    from hubofhubs.intelligence.mind.planner.planning import CueRouter
    parameters = inspect.signature(implementation).parameters
    arm = implementation(plumbing=Plumbing(meter, thinking)) if "plumbing" in parameters else implementation(planner=CueRouter()) if "planner" in parameters else implementation()
    return lambda kind, args: arm.route(args["request"], args.get("context") or None)["route"]


def score_case(fn, case):
    return dict(judge(fn(case["kind"], case["args"]), case), kind=case["kind"])


def aggregate(rows):
    out = {}
    for kind in sorted({r.get("kind") for r in rows} - {None}):
        mine = [r for r in rows if r.get("kind") == kind]
        out[f"{kind}_passed"] = f"{sum(bool(r['ok']) for r in mine)}/{len(mine)}"
    return out
