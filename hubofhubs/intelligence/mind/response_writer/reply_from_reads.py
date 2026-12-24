"""A reply written from material code already read, under the consumer's own short rules and nothing else.

The full answer prompt (``answer.grounded_answer``) carries the rules for every kind of turn: the person's records, evidence, tools, hand-offs. Around a short question about how a product
works they bury the question itself: a bare "What is a quest?" came back as "I can't answer that from your records", and "What can you do?" repeated the answer before it. When the caller
knows the turn is answered from what it read, the writer gets the rules for that one kind of reply, the reads, the conversation, and the message last, set apart from everything else."""
from typing import Any, List, Mapping, Optional, Sequence

from hubofhubs.world.model_plumbing.model import STEP_REPLY, answer_with_reasoning

CONVERSATION_CHARS = 3000
FROM_READS_PROMPT = """{reads}{conversation}{steering}THE MESSAGE TO ANSWER (their latest; answer this one, and use what came before only to understand it):

{message}"""


def reply_from_reads(provider: Any, *, message: str, reads: Sequence[Mapping[str, Any]], rules: str, model: Optional[str], conversation: str = "", steering: str = "") -> str:
    """The reply text. ``reads``: ``{"text"}`` entries, the material to answer from. ``rules``: the whole system prompt. A provider failure is raised to the caller."""
    texts: List[str] = [str(read.get("text") or "").strip() for read in reads or []]
    texts = [text for text in texts if text]
    before = str(conversation or "").strip()[-CONVERSATION_CHARS:]
    prompt = FROM_READS_PROMPT.format(
        reads=("MATERIAL TO ANSWER FROM:\n\n" + "\n\n".join(texts) + "\n\n") if texts else "",
        conversation=f"THE CONVERSATION SO FAR (already answered):\n\n{before}\n\n" if before else "",
        steering=f"WHAT TO CHANGE FROM THE LAST DRAFT:\n\n{steering.strip()}\n\n" if (steering or "").strip() else "",
        message=str(message or "").strip())
    return str(answer_with_reasoning(provider, [{"role": "user", "content": prompt}], model=model, reasoning="minimal", step=STEP_REPLY, system=rules) or "").strip()
