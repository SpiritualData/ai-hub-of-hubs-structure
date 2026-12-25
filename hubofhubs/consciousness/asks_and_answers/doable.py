"""Which of the lines nobody is named for an AI can carry out by itself: one question to the caller's fast model, and nothing where it cannot be answered."""
from typing import Any, Callable, Sequence, Tuple

from hubofhubs.consciousness.asks_and_answers.open_words import Unusable, asked
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

def lines_an_ai_can_do(lines: Sequence[str], ask: Callable[[str], str]) -> Tuple[int, ...]:
    """The positions (from 0) of the lines an AI can do by itself; none when the model gives nothing usable, so that a person is asked."""
    if not lines:
        return ()
    try:
        found: Any = asked(ask, brief_text("doable_lines", {"lines": "\n".join(f"{n}. {line}" for n, line in enumerate(lines, 1))}), "ai")["ai"]
    except Unusable:
        return ()
    return tuple(sorted({n - 1 for n in found if isinstance(n, int) and not isinstance(n, bool) and 0 < n <= len(lines)}))
