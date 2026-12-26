"""Names and words in scripts without Latin letters or without spaces are held apart and found again."""
import pytest

from hubofhubs.intelligence.critical_thinking.esoi_application.any_script import key_of_name
from hubofhubs.intelligence.critical_thinking.esoi_application.elicit import supported
from hubofhubs.intelligence.critical_thinking.esoi_application.folder_specifications import FolderSpecifications
from hubofhubs.intelligence.critical_thinking.what_work_settles.settle import SENTENCE, stands_in

NAMES = {"Japanese": ("防災訓練を続ける", "名簿を更新する"), "Russian": ("Проводить учения", "Обновлять список"), "Arabic": ("إجراء التدريب", "تحديث القائمة"), "Greek": ("Κάνε άσκηση", "Ενημέρωσε λίστα")}


@pytest.mark.parametrize("one, other", NAMES.values(), ids=NAMES)
def test_two_names_in_any_script_become_two_specifications_and_a_repeat_changes_nothing(tmp_path, one, other):
    folder = FolderSpecifications(str(tmp_path))

    def add(table, fields):
        return folder.apply({"op": "add", "table": table, "fields": dict(fields)})
    assert add("intents", {"name": one, "vision_statement": f"{one}."})["status"] == "applied"
    fields = {"problems": {"description": "a"}, "ideals": {"principle": "b"}, "solutions": {"approach": "c", "purpose": "d", "measures_of_success": "e"}}
    made = {}
    for table, rest in fields.items():
        answers = [add(table, {"name": name, **rest}) for name in (one, other, one)]
        assert [answer["status"] for answer in answers] == ["applied", "applied", "unchanged"], answers
        made[table] = [answer["target"] for answer in answers[:2]]
        assert made[table][0] != made[table][1]
    solution = made["solutions"][0]
    assert add("implementations", {"solution_id": solution, "name": other, "description": "f"})["status"] == "applied"
    assert [folder.apply({"op": "milestone", "target": solution, "key": f"{name}."})["status"] for name in (one, other, one)] == ["applied", "applied", "unchanged"]
    assert folder.apply({"op": "add", "table": "knowledge", "fields": {"claim": f"{other}.", "solution_ids": solution, "source": "said"}})["status"] == "applied"


def test_a_plain_name_keeps_its_plain_key_and_long_names_stay_apart():
    assert key_of_name("Sell fresh bread") == "sell-fresh-bread"
    long = "Keep every one of the many volunteers of the lending library informed about "
    assert key_of_name(long + "books") != key_of_name(long + "tools") and len(key_of_name(long + "books")) <= 60
    with pytest.raises(ValueError):
        key_of_name("!?")


def test_what_was_said_is_found_in_a_script_without_spaces():
    said = "名簿は毎年四月に更新します。訓練は秋です。"
    assert stands_in("毎年四月に更新", said) and stands_in("訓練は秋です", said)
    assert not stands_in("四月", said) and not stands_in("毎年五月に更新", said)
    assert supported("毎年四月", said) and not supported("予算", said)
    assert SENTENCE.split("一つ。二つ。")[0] == "一つ。"


def test_a_quote_in_a_script_with_spaces_still_needs_whole_words():
    assert stands_in("cents in integers", "Money is held as cents in integers here") and not stands_in("ents in integers", "Money is held as cents in integers here")
