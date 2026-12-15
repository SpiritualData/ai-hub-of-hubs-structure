"""A small stand-in for ESOI's ``certainty`` named scale (same interface: ``levels``, ``value_of``, ``name_of``, ``level_at``), so these tests run before and without the
library's own scale. The level texts here are test data, not the hub's: the real ones live in ESOI."""
NAMES = {1.0: "Decided", 0.75: "Leaning", 0.5: "Between a few", 0.25: "Guessing", 0.0: "Open"}


class StandIn:
    pass_level = 0.75
    levels = tuple((v, f"meaning of {n}") for v, n in NAMES.items())

    def value_of(self, given):
        if given is None or str(given).strip().lower() == "n/a":
            return "n/a"
        for value, name in NAMES.items():
            if str(given).strip().lower() == name.lower():
                return value
        try:
            number = float(given)
        except (TypeError, ValueError):
            raise ValueError(f"not a level: {given!r}")
        if number not in NAMES:
            raise ValueError(f"not a level: {given!r}")
        return number

    def name_of(self, value):
        return NAMES[float(value)]

    def level_at(self, number):
        return max(value for value in NAMES if value <= float(number))

    def meaning(self, value):
        return f"meaning of {NAMES[float(value)]}"
