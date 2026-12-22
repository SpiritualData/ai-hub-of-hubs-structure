"""Rate a prompt solution: the standard measuring solution that helps an agent define the Tier 1 rating of one prompt.

A rating goes in two steps, cheap first. The deterministic checks run on the prompt as formed (no model): the solution is registered, every slot has an explanatory
phrase, the prompt renders for each set of slots it can ask, the application question is its first line, every spec field the prompt includes appears in it, the reply
schema covers every slot with ESOI's certainty levels, no em dash appears, the size is within a token budget, and each recorded reply of a case fills every slot in the
standard shape. A failing check stops the rating: the spec is fixed first, so no judging is spent on a prompt that is not formed as promised.

Then the judged step is ESOI's own Tier 1 (``esoi.optimization.leaderboard.tier_one``): the default questions (half the weight on the purpose, half shared by the
problems and ideals the solution links to), each answered with a level of the metric's scale and a reason, the score computed from the levels and never typed.
``tier_one_brief`` gives the agent the questions, the level meanings, the spec, the prompt and the case replies to judge; ``record_tier_one`` refuses to record while a
check fails and then writes the answers through ESOI. Standard library plus the hub; ``esoi`` is read inside the functions that need its records."""
from dataclasses import dataclass
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi import implementation

from hubofhubs.world.model_plumbing.solution_prompts import render as forming
from hubofhubs.world.model_plumbing.solution_prompts.records import (INPUT, MIGRATE_SOLUTION, PARAMETER, RATING_SOLUTION, SPEC_WRITER, PromptSolutionError, one_liners_of, prompt_solution)

# Words that speak of a prompt's own making (the prompt it replaced, its token bound). They belong in the metric and the migration accounting; in a prompt they tell the
# model about our work instead of its task. A solution whose task is prompts may say them.
ABOUT_ITS_MAKING = ("hand-written", "it replaced", "they replaced", "its tokens", "their tokens")
DEFAULT_TOKEN_BUDGET = 1800     # the most tokens one formed prompt may take before its knowledge, fixed before any prompt was rated


@dataclass(frozen=True)
class Check:
    name: str
    ok: bool
    detail: str = ""


@dataclass
class PromptRating:
    """The deterministic part of a rating: ``share`` of checks passed and whether ``gate`` (all passed) lets the judged step run."""
    solution_id: str
    checks: List[Check]
    tokens: int
    budget: int

    @property
    def share(self) -> float:
        return sum(c.ok for c in self.checks) / len(self.checks) if self.checks else 0.0

    @property
    def gate(self) -> bool:
        return bool(self.checks) and all(c.ok for c in self.checks)

    def as_dict(self) -> Dict[str, Any]:
        return {"solution_id": self.solution_id, "share": round(self.share, 4), "gate": self.gate, "tokens": self.tokens, "budget": self.budget,
                "checks": [{"name": c.name, "ok": c.ok, "detail": c.detail} for c in self.checks],
                "failed": [c.name for c in self.checks if not c.ok]}


def modes_of(spec: Any) -> List[str]:
    return [m for m, kind in ((forming.INTEGRATING, PARAMETER), (forming.EXISTING, INPUT)) if spec.slots(kind)]


def check_one_render(records: Any, spec: Any, mode: str, budget: int) -> Tuple[List[Check], int]:
    tag = f"[{mode}] "
    try:
        shown = forming.render(records, spec.solution_id, fills=mode)
    except PromptSolutionError as error:
        return [Check(tag + "renders", False, str(error))], 0
    text = shown.text
    kind = PARAMETER if mode == forming.INTEGRATING else INPUT
    shown_slots = set(shown.slots) | set(shown.given)
    # every slot shown appears by name; a slot the model fills carries its phrase (a given slot's phrase is not restated in the lean form)
    phrased = set(shown.slots) | ({s.name for k in (PARAMETER, INPUT) for s in spec.slots(k)} if {"parameters", "inputs"} & set(shown.fields) else set())
    missing = [f"{s.name}" for k in (PARAMETER, INPUT, "output") for s in spec.slots(k) if (s.name in shown_slots or "outputs" in shown.fields)
               and (s.name not in text or (s.what and (s.name in phrased or k == "output") and s.what not in text))]
    levels = forming.level_names()
    fields = {"purpose": spec.purpose, "approach": spec.approach, "measures_of_success": spec.field("measures_of_success")}
    absent = [n for n, v in fields.items() if v and n in shown.fields and v not in text]
    linked = one_liners_of(records, spec.row)
    absent += [f"{table}: {name}" for table in ("problems", "ideals") for name, line in linked[table] if table in shown.fields and line and f"- {name}: {line}" not in text]
    making = [] if spec.solution_id in (SPEC_WRITER, MIGRATE_SOLUTION) else [w for w in ABOUT_ITS_MAKING if w in text]
    schema_slots = sorted(set(shown.schema.get("properties", {})) - {forming.SURENESS})
    checks = [
        Check(tag + "renders", True),
        Check(tag + "question_first", bool(spec.application_question) and text.startswith(f"Question: {spec.application_question}"),
              "the application question is the first line" if spec.application_question else "the spec has no application question"),
        Check(tag + "spec_coverage", not missing and not absent, f"left out: {missing + absent}" if missing or absent else ""),
        Check(tag + "schema_covers_slots", schema_slots == sorted(shown.slots) and bool(shown.slots), f"schema {schema_slots}, asked {sorted(shown.slots)}"),
        Check(tag + "certainty_levels", all(n in text for n in levels) and all(set(shown.schema["properties"][forming.SURENESS]["properties"][s]["enum"]) == set(levels)
                                                                                for s in shown.slots), "every level of the certainty scale is stated and allowed"),
        Check(tag + "no_em_dash", forming.EM_DASH not in text),
        Check(tag + "speaks_of_the_task", not making, f"tells the model about the prompt's own making: {making}" if making else ""),
        Check(tag + "within_token_budget", shown.tokens <= budget, f"{shown.tokens} tokens against a budget of {budget}"),
    ]
    return checks, shown.tokens


def deterministic_checks(records: Any, solution_id: str, cases: Sequence[Mapping[str, Any]] = (), token_budget: int = DEFAULT_TOKEN_BUDGET) -> PromptRating:
    """Run every deterministic check on ``solution_id``. A case is ``{"values": {...}, "fills": "inputs" | "parameters", "reply": "<model reply text>",
    "expect_ok": true}``; its reply is read in the standard shape and must fill every slot asked (or, with ``expect_ok`` false, must be refused)."""
    try:
        spec = prompt_solution(records, solution_id)
    except PromptSolutionError as error:
        return PromptRating(solution_id, [Check("registered", False, str(error))], 0, token_budget)
    checks = [Check("registered", True), Check("slot_phrases", all(s.what and s.what != s.name for k in (PARAMETER, INPUT, "output") for s in spec.slots(k)),
                                               "every slot carries an explanatory phrase beyond its name")]
    modes = modes_of(spec)
    tokens = 0
    for mode in modes:
        found, size = check_one_render(records, spec, mode, token_budget)
        checks += found
        tokens = max(tokens, size)
    if not modes:
        checks.append(Check("has_slots_to_fill", False, "the solution lists no parameters and no inputs, so no reply could fill anything"))
    for n, case in enumerate(cases, 1):
        try:
            shown = forming.render(records, solution_id, case.get("values"), fills=case.get("fills", forming.EXISTING))
            read = forming.parse(shown, case.get("reply", ""))
            want = bool(case.get("expect_ok", True))
            checks.append(Check(f"case_{n}_reply_fills_every_slot", read.ok == want, "" if read.ok == want else f"missing {read.missing}, problems {read.problems}"))
        except PromptSolutionError as error:
            checks.append(Check(f"case_{n}_reply_fills_every_slot", False, str(error)))
    return PromptRating(solution_id, checks, tokens, token_budget)


def verify_reply(filled: Any, verifiers: Optional[Mapping[str, Any]] = None) -> List[Check]:
    """The checks of a reply after the model answered, with no model: the reply fills every slot in the standard shape, each certainty is a level, no value carries
    an em dash, and each slot's own verifier (``{slot: callable(value) -> reasons}``) finds nothing wrong with its value."""
    found = [Check("reply_in_standard_shape", filled.ok, "; ".join(filled.problems + [f"missing {m}" for m in filled.missing]))]
    found.append(Check("reply_has_no_em_dash", forming.EM_DASH not in filled.reply))
    for slot, check in (verifiers or {}).items():
        if slot in filled.values:
            why = list(check(filled.values[slot]))
            found.append(Check(f"slot_{slot}_standards", not why, "; ".join(why)))
    return found


def tier_one_brief(config: Any, records: Any, metric_id: str, arm: str, solution_id: str, cases: Sequence[Mapping[str, Any]] = (),
                   token_budget: int = DEFAULT_TOKEN_BUDGET) -> Dict[str, Any]:
    """What an agent needs to give ESOI's Tier 1 rating of this prompt: the deterministic result, the questions the metric owns (with ids and weights), the meaning
    of each level of its scale, and the prompt as formed. ``config`` is the ESOI configuration of the records."""
    from esoi.optimization.leaderboard import tier_one
    from esoi.structure.intent_registry import registry as registry_module
    loaded = registry_module.load(config)
    metric = tier_one.metric_row(loaded, metric_id)
    scale = tier_one.scale_of(config, metric)
    asked = tier_one.asked_for(config, loaded, metric)
    rating = deterministic_checks(records, solution_id, cases, token_budget)
    spec = prompt_solution(records, solution_id)
    mode = forming.EXISTING if spec.inputs else forming.INTEGRATING
    shown = forming.render(records, solution_id, fills=mode) if rating.gate else None
    return {"solution_id": solution_id, "metric_id": metric_id, "arm": arm, "checks": rating.as_dict(), "may_rate": rating.gate,
            "questions": [{"id": qid, "question": q, "weight": w} for qid, q, w in asked],
            "levels": [{"level": float(v), "meaning": str(scale.meaning(scale.level_at(v)))} for v, _ in scale.levels],
            "prompt": shown.text if shown else "", "case_replies": [c.get("reply", "") for c in cases],
            "how": "answer each question, in order, with one level and one reason; pass them to record_tier_one"}


def record_tier_one(config: Any, records: Any, metric_id: str, arm: str, solution_id: str, answers: Sequence[Tuple[float, str]], by: str,
                    cases: Sequence[Mapping[str, Any]] = (), token_budget: int = DEFAULT_TOKEN_BUDGET, judge: str = "ai", note: str = "") -> Dict[str, str]:
    """Record the Tier 1 rating through ESOI (``answers`` is one ``(level, reason)`` per question of ``tier_one_brief``; the score is computed from them), refused
    while any deterministic check fails."""
    from esoi.optimization.leaderboard import tier_one
    rating = deterministic_checks(records, solution_id, cases, token_budget)
    if not rating.gate:
        raise PromptSolutionError("not rated: fix the prompt solution first, these checks fail: " + ", ".join(c.name for c in rating.checks if not c.ok))
    return tier_one.record(config, metric_id, arm, list(answers), judge=judge, by=by, note=note, evidence=f"deterministic checks {rating.share:.2f}, {rating.tokens} tokens")


@implementation(RATING_SOLUTION, "checks_then_tier_one")
class ChecksThenTierOne:
    """Runs the deterministic checks of a prompt solution and, only when they all pass, gives the agent ESOI's Tier 1 brief and records its answers."""
    REQUIRES = ()

    def __init__(self, records: Any = None, token_budget: int = DEFAULT_TOKEN_BUDGET):
        self.records, self.token_budget = records, token_budget

    def rate(self, solution_id: str, cases: Sequence[Mapping[str, Any]] = ()) -> Dict[str, Any]:
        return deterministic_checks(self.records, solution_id, cases, self.token_budget).as_dict()

    def brief(self, config: Any, metric_id: str, arm: str, solution_id: str, cases: Sequence[Mapping[str, Any]] = ()) -> Dict[str, Any]:
        return tier_one_brief(config, self.records, metric_id, arm, solution_id, cases, self.token_budget)

    def record(self, config: Any, metric_id: str, arm: str, solution_id: str, answers: Sequence[Tuple[float, str]], by: str, **options: Any) -> Dict[str, str]:
        return record_tier_one(config, self.records, metric_id, arm, solution_id, answers, by, token_budget=self.token_budget, **options)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """``python -m hubofhubs.world.model_plumbing.solution_prompts.rating [SOLUTION_ID ...] [--root DIR]``: the deterministic checks of the named prompt solutions
    (every registered one when none is named), found in the records under the hub's package folder; exits 1 when a check fails."""
    import sys
    from pathlib import Path
    from hubofhubs.world.model_plumbing.solution_prompts.records import prompt_solutions, repo_records
    args = list(sys.argv[1:] if argv is None else argv)
    root = Path(args[args.index("--root") + 1]) if "--root" in args else Path(__file__).resolve().parents[3]
    wanted = [a for n, a in enumerate(args) if not a.startswith("--") and (n == 0 or args[n - 1] != "--root")]
    records = repo_records(root)
    failed = 0
    for sid in wanted or prompt_solutions(records):
        done = deterministic_checks(records, sid)
        failed += not done.gate
        print(f"{sid}: {'pass' if done.gate else 'FAIL ' + ', '.join(done.as_dict()['failed'])} ({done.share:.2f} of {len(done.checks)} checks, {done.tokens} tokens of {done.budget})")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
