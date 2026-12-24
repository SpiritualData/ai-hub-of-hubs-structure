"""The one reply to a request whose work lives somewhere the assistant cannot reach and nothing connected covers.

That it cannot be reached is already judged (the consumer's reach verdict); this is the writing call alone. The consumer says why it is out of reach and what the person can do
now in its own product. Nothing is read from the words of the message or of the reply."""
from typing import Any, Optional

from hubofhubs.intelligence.mind.response_writer.reply_from_reads import reply_from_reads
from hubofhubs.intelligence.mind.response_writer.short_reply import NO_TOOLS_RULE, TOOL_CALL

OUT_OF_REACH_RULES = """THEIR LATEST MESSAGE asks for something that lives somewhere you cannot reach. That is settled. Nothing was opened, read, run, changed or queued.
Reply in two or three short sentences:
1. First say what you have not done, naming the thing they asked about, and why.
2. Then give the ways from the facts below that fit what they asked and work now, the quickest first.
Give no figure, result, file content or finding, and no guess at one. Never say that work has started, is queued or will follow. Ask at most one question."""


def say_out_of_reach(provider: Any, *, message: str, facts: str, rules: str, model: Optional[str], conversation: str = "") -> str:
    """The reply, or "" when what was written is a tool call. ``facts``: why it is out of reach and what the person can do now. ``rules``: the consumer's voice and
    standards. A provider failure is raised."""
    system = "\n\n".join(p for p in (rules, OUT_OF_REACH_RULES, str(facts or "").strip(), NO_TOOLS_RULE) if p)
    text = reply_from_reads(provider, message=message, reads=[], rules=system, model=model, conversation=conversation)
    return "" if TOOL_CALL.search(str(text or "")) else text
