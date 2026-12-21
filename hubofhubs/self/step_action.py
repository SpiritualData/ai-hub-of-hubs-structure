"""The kind of step applying a solution is, declared on the solution's own interface and read by the Mind. Standard library only; it imports nothing of the hub, so any interface may use it."""
from typing import Any

DEFAULT_STEP_ACTION = "execute"      # a solution that declares no action is risked as the strongest kind: it may change something


def declares_step_action(action: str):
    """Declare on a solution's interface what kind of step applying it is for risk (``answer``, ``read``, ``search``, ``update`` or ``execute``), so the
    Mind reads it from the solution it picked and keeps no table of its own. Set on the class after it is made, so it is a declared field and not a
    member an arm must carry."""
    def declare(interface: Any) -> Any:
        setattr(interface, "__step_action__", action)   # a dunder, so a Protocol's required members (esoi.protocol_members) never include it
        return interface
    return declare
