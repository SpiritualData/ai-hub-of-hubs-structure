"""Rebuilds cases.json: 60 SimpleQA questions (MIT, https://github.com/openai/simple-evals) with their gold answer and the URLs the dataset verified it against.

The first 40 are the questions of the search_backend set, so a search arm and an answer arm are read on the same cases; 20 more are drawn with seed 20261033 from the
other usable questions (the same rule as search_backend/build_cases.py: a source URL named, none containing "/home"), then all 60 are ordered by dataset index. The first
version of this set held the first 20 of the 40; it was extended on 2026-12-21 because 20 cases could not separate the arms. No real past lookup of the hub or Quest AI Runner has a verified gold answer, so none could be added: the answer and its source are what the check needs.

    python3 evaluation/lookup_answer/build_cases.py [path to simple_qa_test_set.csv]
"""
import ast
import csv
import json
import random
import sys
import urllib.request
from pathlib import Path

URL = "https://openaipublic.blob.core.windows.net/simple-evals/simple_qa_test_set.csv"
SEED = 20261033
EXTRA = 20


def main():
    text = Path(sys.argv[1]).read_text(encoding="utf-8") if len(sys.argv) > 1 else urllib.request.urlopen(URL, timeout=60).read().decode("utf-8")
    rows = list(csv.DictReader(text.splitlines(keepends=True)))
    base = json.loads((Path(__file__).resolve().parent.parent / "search_backend" / "cases.json").read_text(encoding="utf-8"))
    taken = {c["id"] for c in base}
    usable = []
    for index, row in enumerate(rows):
        meta = ast.literal_eval(row["metadata"])
        urls = [u for u in dict.fromkeys(meta.get("urls", [])) if u.startswith("http")]
        if urls and not any("/home" in u for u in urls) and f"simpleqa-{index:04d}" not in taken:
            usable.append(dict(id=f"simpleqa-{index:04d}", area=meta.get("topic", ""), question=row["problem"], gold_urls=urls, answer=row["answer"]))
    cases = sorted(base + random.Random(SEED).sample(usable, EXTRA), key=lambda c: c["id"])
    Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(cases)} cases written")


if __name__ == "__main__":
    main()
