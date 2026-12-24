"""Which open items a person's own message says are finished ("I just finished ordering the wax. What next?").

The record of an item can lag behind the person: a next step chosen from records alone tells them to do again what they just did. One narrow cheap call answers it by number, code
reads the numbers, and nothing here changes a record. Standard library only."""
import logging
import re
from typing import Any, List, Sequence

log = logging.getLogger("hubofhubs.said_done")
ITEMS_ASKED = 100
MESSAGE_CHARS = 600
SAID_DONE_PROMPT = """A person wrote:

{message}

These items are open in their records:

{items}

Which of these items does the message itself say the person has already finished? An item counts only when the message says that very thing is done, not when it is about the same subject, is planned, or is partly done. Answer with the numbers on the last line, separated by commas, or NONE. Write no em dashes."""


def said_done(message: str, items: Sequence[str], ask: Any) -> List[int]:
    """The positions in ``items`` (the open items' names) the message says are finished. [] when none is, when there is no ``ask`` (a prompt to text), or when its reply is no list of numbers."""
    shown = [" ".join(str(item or "").split()) for item in list(items)[:ITEMS_ASKED]]
    if ask is None or not shown or not str(message or "").strip():
        return []
    listing = "\n".join(f"{n}. {name}" for n, name in enumerate(shown, 1))
    try:
        lines = [line.strip() for line in str(ask(SAID_DONE_PROMPT.format(message=str(message).strip()[:MESSAGE_CHARS], items=listing)) or "").splitlines() if line.strip()]
    except Exception as error:      # noqa: BLE001  the records stand
        log.info("said-done check not made: %s: %s", type(error).__name__, error)
        return []
    if not lines or not re.fullmatch(r"[\d\s,.]+", lines[-1]):
        return []
    return sorted({int(n) - 1 for n in re.findall(r"\d+", lines[-1]) if 1 <= int(n) <= len(shown)})
