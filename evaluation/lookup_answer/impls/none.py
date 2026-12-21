"""No arm: an empty answer, so every case fails. No model call."""
ALTERNATIVE = True


def build(meter):
    return lambda kind, args: ("", [])
