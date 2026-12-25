"""The real-case stage of the migration of the certainty prompt: the old hand-written prompt and the one formed from the spec, on the same cases, through the
subscription CLI (no key, no spend), scored by whether the level read equals the case's gold level (null when the words say none). Prints the paired comparison;
``--record`` stores it in migrations/read-how-sure-a-person-is-from-their-words.json. Run: python3 evaluation/read_certainty/real_run.py [--record] [--model claude-haiku]"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from hubofhubs.intelligence.critical_thinking.esoi_application import certainty  # noqa: E402
from hubofhubs.world.model_plumbing.solution_prompts.migrate import FOLDER, compare, spec_digest  # noqa: E402
from hubofhubs.world.model_plumbing.solution_prompts.records import own_records  # noqa: E402
from hubofhubs.world.model_plumbing.solution_prompts.render import render  # noqa: E402

SID = certainty.READ_CERTAINTY
STORED = json.loads((FOLDER / f"{SID}.json").read_text(encoding="utf-8"))
OLD = STORED["old_prompt"]


def old_prompt(case):
    return OLD.replace("{levels}", certainty.phrases()).replace("{words}", case["words"])


def make_new(records):
    def new_prompt(case):
        return render(records, SID, {"words": case["words"], "levels": certainty.phrases()}, certainty=False).text
    return new_prompt


def reading(reply):
    from hubofhubs.world.model_plumbing.solution_prompts.render import FENCE
    raw = FENCE.sub("", str(reply or "").strip())
    start, end = raw.find("{"), raw.rfind("}")
    try:
        found = json.loads(raw[start:end + 1])
    except ValueError:
        return None
    level = found.get("level") if "level" in found else (found.get("values", {}).get("level", {}) or {}).get("value")
    try:
        return certainty.name_of(certainty.number_of(level), None) if level else None
    except ValueError:
        return None


def main():
    from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
    model = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "claude-haiku"
    provider = ClaudeCliProvider(claude_path="claude", timeout_seconds=300, environment=dict(os.environ))
    ask = lambda prompt: provider.answer([{"role": "user", "content": prompt}], model=model)
    cases = json.loads((HERE / "real_cases.json").read_text())
    records = own_records(ROOT / "hubofhubs/intelligence/critical_thinking/esoi_application")
    runs = int(sys.argv[sys.argv.index("--runs") + 1]) if "--runs" in sys.argv else 1
    score = lambda case, reply: 1.0 if reading(reply) == case["gold"] else 0.0
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=runs) as pool:      # a model answers differently each time, so the gate reads the mean of several runs
        each = list(pool.map(lambda _: compare(cases, old_prompt, make_new(records), ask, score), range(runs)))
    old, new = sum(r["old_mean"] for r in each) / runs, sum(r["new_mean"] for r in each) / runs
    done = {"cases": len(cases), "runs": runs, "old_mean": round(old, 4), "new_mean": round(new, 4), "difference": round(new - old, 4), "ok": new >= old, "model": model,
            "old_tokens_per_case": each[0]["old_tokens_per_case"], "new_tokens_per_case": each[0]["new_tokens_per_case"], "per_run": [(r["old_mean"], r["new_mean"]) for r in each],
            "per_case": [{"case": c["case"], "old": sum(r["per_case"][n]["old"] for r in each) / runs, "new": sum(r["per_case"][n]["new"] for r in each) / runs} for n, c in enumerate(each[0]["per_case"])]}
    print(json.dumps({k: v for k, v in done.items() if k != "per_case"}, indent=1))
    print("per case (old, new):", [(c["case"], c["old"], c["new"]) for c in done["per_case"]])
    if "--record" in sys.argv:
        STORED["comparison"], STORED["digest"] = done, spec_digest(records, SID)
        (FOLDER / f"{SID}.json").write_text(json.dumps(STORED, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
