"""BASELINE: character 3-gram cosine, no meaning and no model call. It matches on shared substrings, so it only finds requests that share spelling with an
example. Free, offline, deterministic."""
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from example_matching.common import runner  # noqa: E402

#: The character n-gram size.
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


def build(meter):
    from hubofhubs.api import NearestExample

    def make(examples):
        vectors = [(e["label"], e["example"], grams(e["example"])) for e in examples]

        def search(request, k):
            query = grams(request)
            scored = [{"label": label, "example": example, "score": cosine(query, vector)} for label, example, vector in vectors]
            scored.sort(key=lambda hit: -hit["score"])
            return scored[:max(k, 0)]
        return NearestExample(examples, search=search)
    return runner(make)
