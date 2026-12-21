"""LabeledExamples measured on the answer-requests-with-practiced-operations case set, backed by a deterministic character n-gram search: a real, dependency-free stand-in for the
vector store a consumer supplies, not a model and not a simulation of one (so it carries no ``SIMULATED`` marker). It matches on shared substrings, so it
is explicitly NOT a meaning search: what a true meaning-based (embedding) search adds over it is shown only by a consumer's own vector store, the
``one-real-store`` milestone (tier 3), never by this offline stage.
"""
import math
from collections import Counter
from typing import Any, Dict, List, Mapping, Sequence

from hubofhubs.body.muscle_memory.labeled_examples import LabeledExamples, examples_of

#: The character n-gram size the stand-in search compares on.
N = 3


def grams(text: str) -> Counter:
    padded = f"  {text.lower().strip()}  "
    return Counter(padded[i:i + N] for i in range(max(len(padded) - N + 1, 0)))


def cosine(a: Counter, b: Counter) -> float:
    if not a or not b:
        return 0.0
    dot = sum(count * b.get(gram, 0) for gram, count in a.items())
    norm_a = math.sqrt(sum(count * count for count in a.values()))
    norm_b = math.sqrt(sum(count * count for count in b.values()))
    return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0


def ngram_search(labels: Sequence[Mapping[str, str]]):
    """A real search over ``labels`` (as ``examples_of`` builds them): character n-gram cosine, nothing simulated and nothing meaning-based."""
    vectors = [(label["operation"], label["example"], grams(label["example"])) for label in labels]

    def search(request: str, k: int) -> List[Dict[str, Any]]:
        request_vector = grams(request)
        scored = [{"operation": operation, "example": example, "score": cosine(request_vector, vector)} for operation, example, vector in vectors]
        scored.sort(key=lambda hit: -hit["score"])
        return scored[:max(k, 0)]

    return search


def build(meter):
    def run(kind: str, args: Mapping[str, Any]) -> List[str]:
        operations = args["operations"]
        arm = LabeledExamples(operations=operations, search=ngram_search(examples_of(operations)))
        return [item["name"] for item in arm.recall(args["request"], limit=args["limit"])]

    return run
