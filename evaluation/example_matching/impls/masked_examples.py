"""MaskedExamples (a label ranks by its best example, found by nearness of the texts with names, titles, quoted text, links, dates and amounts replaced by placeholders) over a real embedder from the environment (Voyage when VOYAGE_API_KEY is set, else OpenAI when OPENAI_API_KEY is set): one embedding call
per new text (about 100 short masked texts for the whole case set, well under one cent). The same embedder serves the examples and the requests."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from hubofhubs.self.assembler import arm_needs as needs  # noqa: E402
from example_matching.common import real_embedder, runner  # noqa: E402

PAID = True
REQUIRES = (needs.VOYAGE_SDK, needs.VOYAGE_API, needs.OPENAI_SDK, needs.OPENAI_API, needs.OPENAI_KEY)


def build(meter):
    from hubofhubs.api import MaskedExamples
    embedder = real_embedder(meter)
    return runner(lambda examples: MaskedExamples(examples, embed=embedder.embed), embedder.errors)
