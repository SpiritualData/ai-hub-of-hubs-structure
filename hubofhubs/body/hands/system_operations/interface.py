"""The interface of SystemOperating: a Protocol declared with ``@solution``. Importing this module runs nothing."""
import typing
from typing import Any, Mapping, Sequence, runtime_checkable
from esoi import solution
from hubofhubs.body.hands.system_operations.words import Operation, Passage, Receipt  # noqa: F401  (the words of the interface sit beside it: this module holds only the Protocol)


@solution("carry-out-a-systems-operations", kind="event", entry="offered", example={"request": "add a note to my trip"})
@runtime_checkable
class SystemOperating(typing.Protocol):
    """What a system lets the AI read and change, in one list, and the only way it does either. ``offered`` lists the operations that may serve a request for one person, those that
    are not open to them included, each with the reason. ``subject`` is what the request is about in the system's own terms (the open project, the page), empty when there is none.
    ``carry_out`` runs one by its name and returns a ``Receipt``. It never raises. It refuses a name it did not declare, says which required inputs are missing, and states for
    itself what became of the call. A change that a person has to agree to first comes back ``waiting`` with nothing changed. The system checks who may do what; the caller adds no
    check of its own and reads the answer from the receipt.

    A system that can keep a change for a person's yes also has ``hold``, with the arguments of ``carry_out``. It is called instead of ``carry_out`` for a change when the person's
    standing permission is that changes wait, and always for one that removes, sends or spends (``NEEDS_A_YES``): a system without ``hold`` can't have those made for a request.
    It answers ``waiting`` with nothing changed, or says why it can't. What already waits for a yes, or was given one, it may simply carry out.

    A system that shows what waits only together with the reply, as a card under it, may also have ``unshown(receipts)`` and ``set_aside(receipts)``. The first gives those of these
    waiting receipts that the person has not seen and that can still be taken off; the second takes them off and returns a call that puts everything back as it was. With both, a reply
    that is written again can put what waits up anew, so that the words and the card agree. Without them the writer is told that what waits stays as it is.

    A system whose written texts have a standard also has ``standards(name, inputs)``: for each text the call writes, ``input``, ``text``, ``standard`` in
    words, and ``their_words_stand`` where a text found word for word in what the person said is taken as it is. The flow judges them in the same call that judges the asking, and refuses a text below its standard once, with the standard in the receipt."""

    def offered(self, request: str = "", person: str = "", subject: str = "") -> Sequence[Operation]: ...
    def carry_out(self, name: str, inputs: Mapping[str, Any], person: str = "", subject: str = "") -> Receipt: ...
