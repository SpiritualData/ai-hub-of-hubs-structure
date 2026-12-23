"""Screen quality for a product's screens (ESOI's ``measure-screen-quality``), asked of a strong model that can see.

ESOI holds the scale and the prompt, the product supplies the pictures and who the person is, and the model call is made here. A screen is read once: on the recorded cases no sound screen changed
its result between readings and a poor one did, so a second reading would only have let poor screens through."""
from typing import Any, Callable, Optional, Sequence

STRONG_MODEL = "claude-opus-5-5"      # the model the cases were measured with; a rating names the model that gave it


def seeing(model: str = STRONG_MODEL, plumbing: Optional[Any] = None) -> Callable[[str, Sequence[Any]], str]:
    """The hub's model call as ESOI's measure asks for it: a prompt and pictures in, the reply out."""
    if plumbing is None:
        import hubofhubs
        from hubofhubs.world.model_plumbing.interface import ModelPlumbing
        plumbing = hubofhubs.run(ModelPlumbing)
    return lambda prompt, frames: plumbing.ask(prompt, model, pictures=[f.path for f in frames])


def rate_screen(brief: Any, frames: Sequence[Any], ask: Optional[Callable[[str, Sequence[Any]], str]] = None) -> Any:
    """The rating of one screen. A reply that cannot be read is asked for once more and then raised: it is a failed call and never a refusal."""
    from esoi.optimization.provide_measuring_solutions.measuring.screen_quality import interface as measure
    ask = ask or seeing()
    try:
        return measure.rate(brief, frames, ask)
    except ValueError:
        if brief.lacks() or not frames:
            raise
        return measure.rate(brief, frames, ask)
