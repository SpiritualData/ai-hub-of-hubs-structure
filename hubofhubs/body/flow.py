"""BodyComposition."""
from typing import Any, Mapping
from esoi import implementation
from esoi import Lazy
from hubofhubs.body.internal_context.interface import InternalContexting
from hubofhubs.body.intake_sources.interface import IntakeSourcing
from hubofhubs.body.hands.interface import Connecting
from hubofhubs.body.muscle_memory.interface import Practicing
from hubofhubs.self.steps import listing, skipped, take
from hubofhubs.self.steps import done


@implementation("fit-the-hub-to-a-system", "body")
class BodyComposition:
    """Describes the form of the system: where its data lives (Internal Context), where its requests come from (Intake Sources) and which
    enduring integrations the AI may use (Hands), which common operations it supports and the response each supports (Muscle Memory), and keeps the run record the flow writes. Every part is specified to be adapted to a particular
    system; Body also owns the configuration, environment variables, secrets and stored authentication the tools need."""
    REQUIRES = ()     # the seats it is handed

    def __init__(self, internal: Lazy[InternalContexting], intake: Lazy[IntakeSourcing], hands: Lazy[Connecting],
                 practice: Lazy[Practicing] = None):
        self.internal, self.intake, self.hands, self.practice = internal, intake, hands, practice

    def describe(self, person: str = "") -> Mapping[str, Any]:
        found = [take(self.internal, "give-the-ai-a-systems-internal-context", method="declared"), take(self.intake, "declare-and-read-request-sources", method="sources"),
                 take(self.hands, "make-integrations-accessible-to-the-ai", system=person),
                 take(self.practice, "answer-requests-with-practiced-operations", method="operations") if self.practice is not None else skipped("answer-requests-with-practiced-operations", "the system declared no practiced operations")]
        return {"sources": done(found[0]) or [], "intake": done(found[1]) or [], "integrations": done(found[2]) or [], "operations": done(found[3]) or [], "steps": listing(found)}

    def record_run(self, run: Mapping[str, Any]) -> str:
        return str(done(take(self.internal, "give-the-ai-a-systems-internal-context", method="record", run=run)) or "")
