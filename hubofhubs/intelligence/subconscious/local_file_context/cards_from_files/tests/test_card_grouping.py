"""The grouping of overlapping topic cards is a prompt solution: formed from its record, read in the standard shape, validated by code."""
import json

from hubofhubs.intelligence.subconscious.local_file_context.cards_from_files.context_card_dedup import (
    _dedup_cluster_llm, card_lines_of, groups_from_prompt, is_prompt_echo)


def card(name, *files):
    return {"id": name, "name": name, "keywords": [name], "files": [{"path": f, "symbols": []} for f in files]}


class Provider:
    def __init__(self, groups):
        self.groups, self.prompts = groups, []

    def answer(self, messages, *, model, system=None):
        self.prompts.append(messages[0]["content"])
        return json.dumps({"values": {"groups": {"value": self.groups, "certainty": "Decided"}}})


def test_the_prompt_is_formed_from_the_record_and_gives_the_cards_as_data():
    provider = Provider([[1, 2], [3]])
    cluster = [card("a", "x.py"), card("b", "x.py"), card("c", "y.py")]
    merged = _dedup_cluster_llm(cluster, provider, "m")
    assert len(merged) == 2 and "Which of these topic cards describe the same concept?" in provider.prompts[0]
    assert 'Card 1: "a"' in provider.prompts[0] and "<given" in provider.prompts[0]


def test_groups_that_do_not_cover_every_card_once_leave_the_cluster_unchanged():
    cluster = [card("a", "x.py"), card("b", "x.py")]
    for bad in ([[1]], [[1, 1], [2]], [[1, 3]], "nonsense", []):
        assert _dedup_cluster_llm(cluster, Provider(bad), "m") == cluster


def test_a_reply_that_is_not_the_standard_shape_is_no_grouping():
    class Bare:
        def answer(self, messages, *, model, system=None):
            return "[[1,2]]"
    assert groups_from_prompt(card_lines_of([card("a"), card("b")]), 2, provider=Bare(), model="m") is None


def test_a_named_outcome_heading_is_scaffolding():
    assert is_prompt_echo("Quest outcome: grow the list") and is_prompt_echo("Outcome: grow the list")
    assert not is_prompt_echo("The outcome of the survey was clear")
