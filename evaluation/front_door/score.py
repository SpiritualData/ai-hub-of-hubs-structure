"""Scores Plan and respond to a request where a person meets it: whole requests to ``ahohs run`` in a folder, one new process each, once with each arm of the front door.

The cases are of two kinds. ``plain`` ones are ordinary requests with a known right answer: a fact, a sum, something that stands in a file, something nobody can know. ``specified`` ones are the front-door
cases of ``what_work_settles``: what is specified in the folder has to reach the answer, and what the request settles has to be there for the next one. They are judged as there, by code and by a stronger
model that reads the reply against plain statements. The arm is the declared implementation the run names; everything around it is the hub as it ships."""
import os
from contextlib import contextmanager

from evaluation.what_work_settles import score as sessions
from evaluation.what_work_settles.score import aggregate, score_case  # noqa: F401  the same judging, and the harness reads both here

SOLUTION = "plan-and-respond-to-a-request"
ARMS = {"MindComposition": "mind", "OneRequestFlow": "one_request_flow"}


@contextmanager
def arm(name):
    before = os.environ.get("FRONT_DOOR_ARM")
    os.environ["FRONT_DOOR_ARM"] = f"{SOLUTION}={name}"
    try:
        yield
    finally:
        if before is None:
            del os.environ["FRONT_DOOR_ARM"]
        else:
            os.environ["FRONT_DOOR_ARM"] = before


def adapt(implementation, meter):
    name = ARMS[getattr(implementation, "func", implementation).__name__]
    session = sessions.adapt(implementation, meter)

    def run(folder, door, words):
        with arm(name):
            return session(folder, door, words)
    return run
