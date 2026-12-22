"""The real-case stage of the migration of the context prompts: each hand-written prompt and the one formed from its solution's record, on the same cases,
through the subscription CLI (no key, no spend). The hand-written texts are the ``old_prompt`` of each accounting in ``migrations/``. Scores, per case, 0 or 1:

- write-search-queries-for-a-task: the labelled card is among the top 3 of a search by meaning (local bge-small embeddings) for one of the queries written
  (VEC-012 is left out: its answer is past the window the embedder reads);
- write-keyword-queries-for-a-task: the labelled file is among the top 3 of a BM25 search for one of the queries written;
- choose-relevant-candidates-for-a-task: of the 8 cards nearest the task, the labelled one is kept and at most 3 are kept (0.5 when it is kept among more);
- describe-what-a-task-touches: the reply is one line of at most 20 words with no list mark;
- find-what-records-say-about-a-need: the ids cited over every window of the case (only ids shown in the window count) equal the labelled ones.

Prints the paired comparison per solution; ``--record`` stores it in each ``migrations/<id>.json``.
Run: python3 evaluation/context_prompts/real_run.py [--record] [--model claude-haiku] [--runs 3] [--only <solution id>] [--more]"""
import json
import math
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from hubofhubs.world.model_plumbing.solution_prompts.migrate import FOLDER, compare, spec_digest  # noqa: E402
from hubofhubs.world.model_plumbing.solution_prompts.records import own_records  # noqa: E402
from hubofhubs.world.model_plumbing.solution_prompts.render import FENCE, parse, render  # noqa: E402

RECORDS = own_records(ROOT / "hubofhubs/intelligence/subconscious/context_retriever")
CASES = json.loads((HERE / "real_cases.json").read_text(encoding="utf-8"))
DOCS = {d["id"]: d["text"] for d in CASES["corpus"]}
COUNT, TOP = 3, 3
FORM = [""]      # the form the prompts of a run take (standard or compact); empty is each solution's recorded form
UNIT_CHARS, WINDOW_CHARS, MOST, LENGTH = 600, 6000, 6, 300
# A case a search by meaning cannot reach through its content: the answer sits past the 512-token window bge-small reads, so a hit is chance on the card's title
# (the production consumer's index-by-meaning metric records it as a known miss). Kept for the keyword and candidate suites, left out of the meaning suite.
UNREACHABLE_BY_MEANING = {"VEC-012"}
PADDING = "Written at the end of a long day with plenty of other words around it to make the record a realistic length for a journal."


def old_text(sid):
    return json.loads((FOLDER / f"{sid}.json").read_text(encoding="utf-8"))["old_prompt"]


def json_of(reply):
    raw = FENCE.sub("", str(reply or "").strip())
    start, end = raw.find("{"), raw.rfind("}")
    try:
        return json.loads(raw[start:end + 1]) if start >= 0 and end > start else None
    except ValueError:
        return None


def shown(sid, values):
    return render(RECORDS, sid, values, form=FORM[0])


def new_value(sid, values, reply, slot):
    return parse(shown(sid, values), reply).values.get(slot)


class Embeddings:
    """bge-small vectors of the handbook's cards, made once."""
    def __init__(self):
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        from fastembed import TextEmbedding
        self.model = TextEmbedding("BAAI/bge-small-en-v1.5", cache_dir=os.environ.get("FASTEMBED_CACHE_PATH", os.path.expanduser("~/.cache/fastembed")))
        self.ids = list(DOCS)
        self.matrix = [self.unit(v) for v in self.model.embed([DOCS[i] for i in self.ids])]

    @staticmethod
    def unit(v):
        norm = math.sqrt(sum(x * x for x in v)) or 1.0
        return [x / norm for x in v]

    def nearest(self, text, k):
        q = self.unit(next(iter(self.model.embed([text]))))
        sims = [sum(a * b for a, b in zip(q, row)) for row in self.matrix]
        return [self.ids[i] for i in sorted(range(len(sims)), key=lambda i: -sims[i])[:k]]


def bm25_top(query, k):
    tokens = lambda t: re.findall(r"[a-z0-9]+", t.lower())
    docs = {i: tokens(t) for i, t in DOCS.items()}
    avg = sum(len(d) for d in docs.values()) / len(docs)
    q = tokens(query)
    def score(d):
        total = 0.0
        for term in set(q):
            df = sum(term in x for x in docs.values())
            tf = d.count(term)
            if tf:
                total += math.log(1 + (len(docs) - df + 0.5) / (df + 0.5)) * tf * 2.2 / (tf + 1.2 * (0.25 + 0.75 * len(d) / avg))
        return total
    ranked = sorted(docs, key=lambda i: -score(docs[i]))
    return [i for i in ranked[:k] if score(docs[i]) > 0]


def lines_of(reply):
    return [line.strip() for line in str(reply or "").splitlines() if line.strip() and not line.strip().startswith("#")][:COUNT]


def query_list(value):
    return [str(q).strip() for q in (value or []) if str(q).strip()][:COUNT] if isinstance(value, list) else []


def search_suite(sid, find, emb):
    old = old_text(sid)
    pool = CASES["search"] + (CASES.get("search_more", []) if "--more" in sys.argv else [])      # --more: the 32 further labelled questions as well
    cases = [c for c in pool if sid != "write-search-queries-for-a-task" or c["id"] not in UNREACHABLE_BY_MEANING]
    old_prompt = lambda c: old.replace("{num_queries}", str(COUNT)).replace("{task_text}", c["task"])
    new_prompt = lambda c: shown(sid, {"task": c["task"], "count": COUNT}).text

    def score(case, reply):
        queries = lines_of(reply) if not reply.lstrip().startswith(("{", "`")) else query_list(new_value(sid, {"task": case["task"], "count": COUNT}, reply, "queries"))
        return 1.0 if any(case["relevant"] in find(q) for q in queries) else 0.0
    return cases, old_prompt, new_prompt, score


def candidates_of(case, emb):
    return emb.nearest(case["task"], 8)


def review_suite(emb):
    sid = "choose-relevant-candidates-for-a-task"
    old = old_text(sid)
    cases = [dict(c, candidates=candidates_of(c, emb)) for c in CASES["search"]]
    items = lambda c: [f"[{i}] id={d} | {DOCS[d][:200].replace(chr(10), ' ')}" for i, d in enumerate(c["candidates"])]
    old_prompt = lambda c: old.replace("{task_text}", c["task"]).replace("{items_text}", "\n".join(items(c)))
    new_prompt = lambda c: shown(sid, {"task": c["task"], "candidates": items(c)}).text

    def score(case, reply):
        if reply.lstrip().startswith(("{", "`")):
            value = new_value(sid, {"task": case["task"], "candidates": items(case)}, reply, "relevant") or []
            picked = {int(v) for v in value if str(v).strip().lstrip("-").isdigit()} if isinstance(value, list) else set()
        else:
            text = reply.strip().lower()
            picked = set() if text in ("", "none") else {int(p) for p in text.replace(";", ",").split(",") if p.strip().isdigit()}
        kept = [case["candidates"][i] for i in picked if 0 <= i < len(case["candidates"])]
        return 0.0 if case["relevant"] not in kept else (1.0 if len(kept) <= 3 else 0.5)
    return cases, old_prompt, new_prompt, score


def association_suite():
    sid = "describe-what-a-task-touches"
    old = old_text(sid)
    old_prompt = lambda c: old.replace("{task_text}", c["task"]).replace("{region_desc}", c["region"])
    new_prompt = lambda c: shown(sid, {"task": c["task"], "region": c["region"]}).text

    def score(case, reply):
        text = new_value(sid, {"task": case["task"], "region": case["region"]}, reply, "description") if reply.lstrip().startswith(("{", "`")) else reply
        text = str(text or "").strip()
        listed = bool(re.search(r"^\s*([-*•]|\d+[.)])\s", text, re.M))
        return 1.0 if text and "\n" not in text and len(text.split()) <= 20 and not listed else 0.0
    return CASES["association"], old_prompt, new_prompt, score


def windows(case):
    out = []
    for group in case["groups"]:
        matter = {int(n): t for n, t in group.get("matter", {}).items()}
        units = [(f"{group['id']}:{n}", (matter.get(n) or f"filler entry {n} about the weather and errands") + f". {PADDING}") for n in range(group["count"])]
        current, used = [], 0
        for uid, text in units:
            text = text[:UNIT_CHARS]
            if current and used + len(text) > WINDOW_CHARS:
                out.append((group["title"], current))
                current, used = [], 0
            current.append((uid, text))
            used += len(text)
        if current:
            out.append((group["title"], current))
    return out


def digest_suite():
    sid = "find-what-records-say-about-a-need"
    head, tail = old_text(sid).split("\n\n=====\n\n")
    flat = [dict(case, window=w, wid=f"{case['id']}#{n}") for case in CASES["digest"] for n, w in enumerate(windows(case))]
    block = lambda w: "\n\n".join(f"[{i}] {t}" for i, t in w[1])
    old_prompt = lambda c: (head.replace("{finding_chars}", str(LENGTH)).replace("{max_findings}", str(MOST)).replace("{need}", c["need"]).replace("{background}", "(none given)")
                            .replace("{no_em_dash}", "Never use em dashes; use two sentences, a comma, a colon, or parentheses instead. When you write in English, use American spelling (for example practice, color, organize).")
                            .replace("{{", "{").replace("}}", "}") + "\n\n" + tail.replace("{group_title}", c["window"][0]).replace("{records}", block(c["window"])))
    values = lambda c: {"need": c["need"], "background": "(none given)", "group": c["window"][0], "records": block(c["window"]), "most_findings": MOST, "finding_length": LENGTH}
    new_prompt = lambda c: shown(sid, values(c)).text
    cited = {}

    def score(case, reply):
        valid = {i for i, _ in case["window"][1]}
        found = json_of(reply) or {}
        rows = found.get("findings") if "findings" in found else new_value(sid, values(case), reply, "findings")
        ids = {str(i) for r in (rows or []) if isinstance(r, dict) for i in (r.get("source_ids") or []) if str(i) in valid}
        cited.setdefault(case["id"], []).append(ids)
        return 1.0
    return flat, old_prompt, new_prompt, score, cited


def digest_compare(ask, runs):
    """Per window both prompts are asked; a case scores 1 when the ids cited over all its windows equal the labelled ones."""
    flat, old_prompt, new_prompt, _, _ = digest_suite()
    from hubofhubs.intelligence.mind.context_intake.doctrine import estimate_tokens

    def one_run(_):
        got = {"old": {}, "new": {}}
        for c in flat:
            for arm, prompt in (("old", old_prompt), ("new", new_prompt)):
                reply = ask(prompt(c))
                valid = {i for i, _ in c["window"][1]}
                found = json_of(reply) or {}
                if "values" in found:
                    rows = ((found.get("values") or {}).get("findings") or {}).get("value")
                else:
                    rows = found.get("findings")
                ids = {str(i) for r in (rows or []) if isinstance(r, dict) for i in (r.get("source_ids") or []) if str(i) in valid}
                got[arm].setdefault(c["id"], set()).update(ids)
        return {arm: {cid: 1.0 if ids == set(next(x for x in CASES["digest"] if x["id"] == cid)["expect_cited"]) else 0.0 for cid, ids in got[arm].items()} for arm in got}
    with ThreadPoolExecutor(max_workers=runs) as pool:
        each = list(pool.map(one_run, range(runs)))
    cases = [c["id"] for c in CASES["digest"]]
    old = sum(sum(r["old"].values()) / len(cases) for r in each) / runs
    new = sum(sum(r["new"].values()) / len(cases) for r in each) / runs
    tokens = [sum(estimate_tokens(p(c)) for c in flat) / len(cases) for p in (old_prompt, new_prompt)]
    return {"cases": len(cases), "windows": len(flat), "runs": runs, "old_mean": round(old, 4), "new_mean": round(new, 4), "difference": round(new - old, 4), "ok": new >= old,
            "old_tokens_per_case": round(tokens[0], 1), "new_tokens_per_case": round(tokens[1], 1),
            "per_run": [(sum(r["old"].values()) / len(cases), sum(r["new"].values()) / len(cases)) for r in each],
            "per_case": [{"case": cid, "old": sum(r["old"][cid] for r in each) / runs, "new": sum(r["new"][cid] for r in each) / runs} for cid in cases]}


def paired(cases, old_prompt, new_prompt, score, ask, runs):
    with ThreadPoolExecutor(max_workers=runs) as pool:
        each = list(pool.map(lambda _: compare(cases, old_prompt, new_prompt, ask, score), range(runs)))
    old, new = sum(r["old_mean"] for r in each) / runs, sum(r["new_mean"] for r in each) / runs
    return {"cases": len(cases), "runs": runs, "old_mean": round(old, 4), "new_mean": round(new, 4), "difference": round(new - old, 4), "ok": new >= old,
            "old_tokens_per_case": each[0]["old_tokens_per_case"], "new_tokens_per_case": each[0]["new_tokens_per_case"], "per_run": [(r["old_mean"], r["new_mean"]) for r in each],
            "per_case": [{"case": c["case"], "old": sum(r["per_case"][n]["old"] for r in each) / runs, "new": sum(r["per_case"][n]["new"] for r in each) / runs}
                         for n, c in enumerate(each[0]["per_case"])]}


def main():
    from hubofhubs.world.model_plumbing.vendor_model_caller.claude_cli import ClaudeCliProvider
    model = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "claude-haiku"
    runs = int(sys.argv[sys.argv.index("--runs") + 1]) if "--runs" in sys.argv else 1
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else ""
    provider = ClaudeCliProvider(claude_path="claude", timeout_seconds=300, environment=dict(os.environ))
    ask = lambda prompt: provider.answer([{"role": "user", "content": prompt}], model=model)
    emb = Embeddings()
    suites = {"write-search-queries-for-a-task": lambda: search_suite("write-search-queries-for-a-task", lambda q: emb.nearest(q, TOP), emb),
              "write-keyword-queries-for-a-task": lambda: search_suite("write-keyword-queries-for-a-task", lambda q: bm25_top(q, TOP), emb),
              "choose-relevant-candidates-for-a-task": lambda: review_suite(emb), "describe-what-a-task-touches": association_suite}
    results = {}
    for sid, make in suites.items():
        if not only or only == sid:
            results[sid] = paired(*make(), ask, runs)
    if not only or only == "find-what-records-say-about-a-need":
        results["find-what-records-say-about-a-need"] = digest_compare(ask, runs)
    for sid, done in results.items():
        done["model"] = model
        print(sid, json.dumps({k: v for k, v in done.items() if k not in ("per_case", "per_run")}))
        if "--record" in sys.argv:
            path = FOLDER / f"{sid}.json"
            stored = json.loads(path.read_text(encoding="utf-8"))
            stored["comparison"], stored["digest"] = done, spec_digest(RECORDS, sid)
            path.write_text(json.dumps(stored, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
