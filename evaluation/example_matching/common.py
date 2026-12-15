"""Shared by the arms of the Example Matching evaluation: one matching object per set of examples (so each example is embedded once, and each text at most
once over the whole run), the call timing, and the real embedder taken from the environment through the hub's own embedder factories."""
import sys
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from priced import first_env  # noqa: E402

#: How often a failing embedding call is tried, and the first pause in seconds (it grows with each try).
RETRIES = 4
PAUSE = 10
KEYS = {"voyage": ("VOYAGE_API_KEY",), "openai": ("OPENAI_API_KEY",)}


class Embedder:
    """Wraps a real embedder; ``embed`` is the one method the meter counts (a call that reaches the vendor, so a text seen before costs nothing)."""

    def __init__(self, raw: Callable[[List[str]], Sequence[Sequence[float]]]):
        self.raw = raw
        self.known: Dict[str, Sequence[float]] = {}
        self.errors: List[str] = []     # a call that still failed after its retries: the arm swallows it, so the run reads it from here and fails the case

    def embed(self, texts: List[str]) -> List[Sequence[float]]:
        missing = list(dict.fromkeys(text for text in texts if text not in self.known))
        if missing:
            self.known.update(zip(missing, self.call(missing)))
        return [self.known[text] for text in texts]


    def call(self, texts: List[str]) -> Sequence[Sequence[float]]:
        """The vendor call, retried with a growing pause (a rate limit passes); the last failure is kept in ``errors`` and raised."""
        for attempt in range(RETRIES):
            try:
                return self.raw(texts)
            except Exception as exc:  # noqa: BLE001 -- any vendor failure is retried, then reported
                if attempt == RETRIES - 1:
                    self.errors.append(f"{type(exc).__name__}: {str(exc)[:200]}")
                    raise
                time.sleep(PAUSE * (attempt + 1))
        raise RuntimeError("unreachable")


def real_embedder(meter: Any) -> Embedder:
    """Voyage when ``VOYAGE_API_KEY`` is set, else OpenAI when ``OPENAI_API_KEY`` is set, else a clear stop (a gap, not a failure). One embedder serves
    examples and requests alike."""
    from hubofhubs.body.internal_context.card_store import embedders
    voyage, openai = first_env(*KEYS["voyage"]), first_env(*KEYS["openai"])
    if voyage:
        meter.model = f"voyage:{embedders.DEFAULT_VOYAGE_MODEL}"
        raw = embedders.make_voyage_embedder(api_key=voyage)
    elif openai:
        meter.model = f"openai:{embedders.DEFAULT_OPENAI_EMBEDDING_MODEL}"
        raw = embedders.make_openai_embedder(api_key=openai)
    else:
        raise RuntimeError("no VOYAGE_API_KEY or OPENAI_API_KEY in the environment: a real embedder cannot be run here")
    return meter.wrap(Embedder(raw), ("embed",))


def runner(make: Callable[[Sequence[Mapping[str, str]]], Any], errors: List[str] = ()) -> Callable[[str, Mapping[str, Any]], Dict[str, Any]]:
    """``fn(kind, args)`` for the harness: the matching ``make(examples)`` builds (kept per set of examples), asked for ``args["limit"]`` candidates; the
    result carries the rows and the seconds one ``nearest`` call took. The arm never raises, so an embedding failure (``errors``) would read as "nothing is
    close"; the run raises it instead and the case fails with the vendor's message."""
    made: Dict[tuple, Any] = {}

    def run(kind: str, args: Mapping[str, Any]) -> Dict[str, Any]:
        key = tuple((e["label"], e["example"]) for e in args["examples"])
        if key not in made:
            made[key] = make(args["examples"])
        started = time.perf_counter()
        rows = list(made[key].nearest(args["request"], args["limit"], leave_out=[args["request"]]))
        if errors:
            raise RuntimeError(f"embedding failed: {errors.pop()}")
        return {"rows": rows, "seconds": time.perf_counter() - started}
    return run
