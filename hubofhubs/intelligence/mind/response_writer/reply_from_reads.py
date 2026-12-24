"""A reply written from material code already read, under the consumer's own short rules and nothing else.

The full answer prompt (``answer.grounded_answer``) carries the rules for every kind of turn: the person's records, evidence, tools, hand-offs. Around a short question about how a product
works they bury the question itself: a bare "What is a quest?" came back as "I can't answer that from your records", and "What can you do?" repeated the answer before it. When the caller
knows the turn is answered from what it read, the writer gets the rules for that one kind of reply, the reads, the conversation, and the message last, set apart from everything else."""
import logging
import re
from typing import Any, List, Mapping, Optional, Sequence

from hubofhubs.world.model_plumbing.model import STEP_REPLY, answer_with_reasoning

log = logging.getLogger("hubofhubs.reply_from_reads")
CONVERSATION_CHARS = 3000
LEFT_OUT = """

You wrote this:

{reply}

It leaves out steps of the list it follows:
{steps}

Write the whole reply again with each of them as its own step, in the list's order, and everything else kept. The person never saw the first one: do not mention it."""
FROM_READS_PROMPT = """{reads}{conversation}{steering}THE MESSAGE TO ANSWER (their latest; answer this one, and use what came before only to understand it):

{message}"""


NUMBERED = re.compile(r"\s*\d+[.)]\s+(.*)")
BOLD = re.compile(r"\*\*(.+?)\*\*")
OPTIONAL = re.compile(r"\W*(optional|if you (?:want|like|wish))\b", re.IGNORECASE)      # a step the list itself says may be left out


def skipped_steps(reply: str, texts: Sequence[str]) -> List[str]:
    """The steps of a numbered list in the material that ``reply`` walks through and leaves out. A step is known by the names in bold it tells the person to use (its own heading, bold at its
    start, is no such name); a list is walked through when the reply has steps too and names at least half of the list's named steps, two or more. Code compares names and reads no meaning."""
    if sum(1 for line in str(reply or "").splitlines() if NUMBERED.match(line)) < 2:
        return []
    said, skipped, run = reply.lower(), [], []
    for line in [line for text in texts for line in [*str(text).splitlines(), ""]] + [""]:
        step = NUMBERED.match(line)
        if step:
            run.append(step.group(1))
            continue
        if run:
            named = [(text, [b for b in BOLD.findall(text) if not (text.startswith(f"**{b}**") and b.rstrip()[-1:] in ".:")]) for text in run]
            named = [(text, names) for text, names in named if names]
            left = [text for text, names in named if not OPTIONAL.match(text) and not any(name.lower() in said for name in names)]
            if len(named) - len(left) >= 2 and 2 * (len(named) - len(left)) >= len(named):
                skipped += [text for text in left if text not in skipped]
            run = []
    return skipped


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

    def write(text: str) -> str:
        return str(answer_with_reasoning(provider, [{"role": "user", "content": text}], model=model, reasoning="minimal", step=STEP_REPLY, system=rules) or "").strip()

    reply = write(prompt)
    left_out = skipped_steps(reply, texts)
    log.info("reply from %d reads, %d of its list's steps left out", len(texts), len(left_out))
    return (write(prompt + LEFT_OUT.format(reply=reply, steps="\n".join(f"- {step}" for step in left_out))) or reply) if left_out else reply
