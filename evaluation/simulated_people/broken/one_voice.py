"""BASELINE: the naive first draft of a cast, that gives every person the first value of every difference, so thirty people are one
voice. Zero model calls."""


def build(meter):
    def run(kind, args):
        differences = args["population"]["differences"]
        cell = {name: str(values[0]) for name, values in differences.items()}
        cast = [{"representative": f"simulated-{args['role']}-{index}", "character": True, "simulated": True, "role": args["role"], "traits": dict(cell)}
                for index in range(args["count"])]
        return {"first": cast, "again": [dict(person) for person in cast]}
    return run
