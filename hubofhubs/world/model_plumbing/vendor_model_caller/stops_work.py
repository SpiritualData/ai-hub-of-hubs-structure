"""Whether a failed model call says nothing further can run now (a usage limit, an invalid login). Standard library only, so any part that makes
many model calls can import it to stop at the first one instead of trying the rest."""
from __future__ import annotations


def stops_work(error: BaseException) -> bool:
    """True when ``error``, or an error in its cause chain, carries ``stops_work = True`` (``UsageLimitError`` and ``AuthenticationError`` do)."""
    seen = set()
    while error is not None and id(error) not in seen:
        seen.add(id(error))
        if getattr(error, "stops_work", False) is True:
            return True
        error = error.__cause__ or error.__context__
    return False
