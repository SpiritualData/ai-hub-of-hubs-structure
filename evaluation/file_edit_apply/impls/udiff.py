"""ALTERNATIVE: one call in Aider's unified-diff format (hunks found by content, no line numbers), applied in-process by a small applier of this folder, one retry. Not hub code: it
is the comparison for the formats the hub ships."""
from file_edit_apply import one_call
from file_edit_apply.one_call_arm import make

PAID = True
ALTERNATIVE = True


def build(meter, tier=None):
    return make(meter, tier, one_call.UDIFF_SYSTEM, one_call.apply_udiff)
