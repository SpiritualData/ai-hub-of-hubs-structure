"""A grounded draft takes back only what the material does not hold: an optional sentence is taken out, a needed one is written again."""
import json

from hubofhubs.intelligence.critical_thinking.grounded_draft import keep_to_material, with_nearest_lines

DRAFT = [{"description": "Customers ask for refills.", "why": "The launch moved."}, {"description": "Tom mentioned a refill.", "why": ""}]


def answering(failing, fixes=(), again=()):
    asked = []

    def ask(prompt):
        asked.append(prompt)
        return json.dumps({"failing": failing if len(asked) <= 2 else list(again), "judged": 3} if "<claims>" in prompt else {"fixes": list(fixes)})
    return ask, asked


def test_an_optional_sentence_is_taken_out_and_a_needed_one_is_written_again():
    ask, asked = answering([1, 2], [{"index": 0, "words": "Tom mentioned a refill."}, {"index": 5, "words": "y"}])
    assert keep_to_material(ask, "Tom: refill", DRAFT, ("why",)) == {0: {"why": "", "description": "Tom mentioned a refill."}}
    assert "The launch moved." not in asked[2]


def test_a_sentence_that_still_says_too_much_when_written_again_comes_back_empty():
    ask, _ = answering([1], [{"index": 0, "words": "Everybody wants refills."}], again=[1])
    assert keep_to_material(ask, "Tom: refill", [{"description": "Customers ask for refills."}]) == {0: {"description": ""}}


def test_what_is_supported_is_read_twice_and_changes_nothing():
    ask, asked = answering([])
    assert keep_to_material(ask, "Tom: refill", DRAFT) == {} and len(asked) == 2


def test_an_unreadable_reply_changes_nothing():
    assert keep_to_material(lambda prompt: "no", "m", [{"description": "d"}]) == {}
    assert keep_to_material(lambda prompt: "{}", "m", []) == {}


def test_a_sentence_is_shown_with_the_lines_closest_to_it():
    material = "Tom: asked for a refill\nAlba: gives gifts in sets of three\nwax arrives on Monday"
    shown = with_nearest_lines(["Alba wants gifts in sets."], material)[0].split("\n")
    assert shown[0] == "Alba wants gifts in sets." and "Alba: gives gifts" in shown[1] and all("wax" not in line for line in shown)
