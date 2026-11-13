"""A model is never handed a whole collection: whatever the size of the collection, what reaches a model-facing step is bounded by a token budget or a page ceiling, and what was left out is
counted and described (hub CLAUDE.md, "A model is never handed a whole collection"). Add every new model-facing builder of a collection here."""
import json
from datetime import date

from hubofhubs.the_intelligence.subconscious.context_retriever.units import tokens_of
from hubofhubs.the_intelligence.subconscious.focus_context.judge import MAX_PAGES, PAGE_SIZE, RelevanceJudge
from hubofhubs.the_intelligence.subconscious.focus_context.notes import Note
from hubofhubs.the_intelligence.subconscious.focus_context.retrieval_plan import Slice, plan_retrieval, ReadSource, shortlist

BIG = [Note(id=f"n{i}", title=f"Goal {i % 7} follow up on the offer", text=f"the offer email for batch {i}", due=f"2026-0{1 + i % 9}-{1 + i % 27:02d}", status="open") for i in range(5000)]


def test_the_shortlist_of_a_huge_collection_stays_within_its_budget_and_says_what_it_left_out():
    got = shortlist(BIG, Slice(statuses=("open",)), request="the offer", budget_tokens=500, today=date(2026, 11, 13))
    assert got.tokens <= 500 and sum(tokens_of(n.body()) for n in got.notes) <= 500
    assert got.left_out == got.relevant - len(got.notes) > 4000 and got.digest.startswith(f"{got.left_out} more not shown")


def test_the_relevance_judge_never_reviews_more_than_its_page_ceiling():
    shown = []

    def ask(prompt):
        shown.append(prompt.count("\n["))
        return json.dumps({"relevant": [1]})
    verdict = RelevanceJudge(ask).judge("the offer", BIG[:2000], "")
    assert verdict.reviewed <= MAX_PAGES * PAGE_SIZE and len(shown) <= 2 * MAX_PAGES      # two views a page


def test_a_plan_is_asked_with_source_descriptions_not_with_the_collection():
    prompts = []
    plan_retrieval(lambda p: prompts.append(p) or "{}", "what is overdue?", [ReadSource("goals", "the goals with their due days")], date(2026, 11, 13))
    assert prompts and len(prompts[0]) < 1500 and "Goal 3" not in prompts[0]
