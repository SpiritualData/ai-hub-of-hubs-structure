"""MatchedPaths over a real embedder from the environment (Voyage when VOYAGE_API_KEY is set, else OpenAI when OPENAI_API_KEY is set): one embedding call per new
text (the earlier requests, the declared examples and the held-out requests, about 300 short texts for the whole case set, a fraction of a cent). The same
embedder measures the earlier requests and the declared examples."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from hubofhubs.self.assembler import arm_needs as needs  # noqa: E402
from example_matching.common import real_embedder  # noqa: E402

PAID = True
REQUIRES = (needs.VOYAGE_SDK, needs.VOYAGE_API, needs.OPENAI_SDK, needs.OPENAI_API, needs.OPENAI_KEY)


def build(meter):
    from hubofhubs.api import MatchedPaths
    embedder = real_embedder(meter)

    def run(kind, args):
        arm = MatchedPaths(args["history"], scope_tags=args["scope_tags"], embed=embedder.embed, declared=args.get("declared", ()))
        got = arm.pathway(args["request"], limit=4)
        if embedder.errors:
            raise RuntimeError(f"embedding failed: {embedder.errors.pop()}")
        return [{"kind": s["kind"], "name": s["name"], "args": s["args"]} for s in got]
    return run
