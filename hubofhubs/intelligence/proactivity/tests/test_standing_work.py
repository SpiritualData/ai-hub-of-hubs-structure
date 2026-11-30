"""The standing work standard is a prompt constant of the public api: nine numbered points, no em dash, generic wording."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from hubofhubs.api import INCOMING_ITEMS_STANDARD, STANDING_INSTRUCTIONS_STANDARD, STANDING_WORK_STANDARD  # noqa: E402


def test_standing_work_standard_has_nine_numbered_points_and_generic_wording():
    text = STANDING_WORK_STANDARD
    assert text.startswith("STANDING WORK STANDARD.")
    assert re.findall(r"^(\d)\. [A-Z]", text, flags=re.M) == [str(n) for n in range(1, 10)]
    assert "—" not in text and "quest" not in text.lower()


def test_standing_instructions_standard_has_five_points_human_intent_first_and_generic_wording():
    text = STANDING_INSTRUCTIONS_STANDARD
    assert text.startswith("STANDING INSTRUCTIONS STANDARD.")
    assert re.findall(r"^(\d)\. [A-Z]", text, flags=re.M) == [str(n) for n in range(1, 6)]
    assert text.index("1. HUMAN INTENT FIRST") < text.index("2. ")
    assert "\u2014" not in text and "quest" not in text.lower()
    assert len(text) <= 1400  # it rides in every brief, so it holds itself to its own point 2



def test_incoming_items_standard_has_six_points_applied_means_nothing_more_owed_and_generic_wording():
    text = INCOMING_ITEMS_STANDARD
    assert text.startswith("INCOMING ITEMS STANDARD.")
    assert re.findall(r"^(\d)\. [A-Z]", text, flags=re.M) == [str(n) for n in range(1, 7)]
    assert "4. APPLIED MEANS NOTHING MORE IS OWED" in text
    assert "—" not in text and "quest" not in text.lower()
    assert len(text) <= 1800  # rides in every brief that carries incoming items
