"""The one signal the Nervous System sends: a severity and a reason. Standard library only.

The Nervous System says how risky the next step is and why; it does not route. What to do with the signal belongs to the parts that own
it: Judgment Calls decides for the person whether to ask, proceed or decline (it owns asking), and Planner and Delegation own the routing that
an overseer used to hint at (answer now, hand the work to an agent session, change course). A step the rules cannot classify is ``medium``,
never ``none``: an unchecked step is not a safe one."""
from dataclasses import dataclass, field
from typing import Iterator, Tuple

NONE, LOW, MEDIUM, HIGH = "none", "low", "medium", "high"
SEVERITIES = (NONE, LOW, MEDIUM, HIGH)
RANK = {name: index for index, name in enumerate(SEVERITIES)}

@dataclass(frozen=True)
class RiskSignal:
    """How risky the next step is (``severity``: none, low, medium or high) and why (``reason``, one user-safe sentence, empty for none).
    ``degraded`` is true when ``none`` is only what an engine fell back to after a failure, never a verdict."""
    severity: str = NONE
    reason: str = ""
    degraded: bool = False
    risk_class: str = ""      # the kind of risk (payment, sending, ...); empty when the step could not be classified

    def at_least(self, severity: str) -> bool:
        return RANK[self.severity] >= RANK[severity]


@dataclass(frozen=True)
class RiskReport:
    """The top risk signals of a step, most important first. ``top`` is the first signal; ``severity``, ``reason`` and ``degraded`` are the top's, so a consumer that
    wants one signal reads the report as it would a ``RiskSignal``. An empty report is severity none."""
    signals: Tuple[RiskSignal, ...] = field(default_factory=tuple)

    @property
    def top(self) -> RiskSignal:
        return self.signals[0] if self.signals else RiskSignal()

    @property
    def severity(self) -> str:
        return self.top.severity

    @property
    def reason(self) -> str:
        return self.top.reason

    @property
    def degraded(self) -> bool:
        return self.top.degraded

    @property
    def risk_class(self) -> str:
        return self.top.risk_class

    def at_least(self, severity: str) -> bool:
        return self.top.at_least(severity)

    def __iter__(self) -> Iterator[RiskSignal]:
        return iter(self.signals)

    def __len__(self) -> int:
        return len(self.signals)
