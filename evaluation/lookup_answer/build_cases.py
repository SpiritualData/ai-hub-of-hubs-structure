"""Rebuilds cases.json: the first 20 questions of the search_backend set (SimpleQA, MIT, https://github.com/openai/simple-evals) with their gold answer and the URLs
the dataset verified the answer against. The same questions as the search check, so a search arm and an answer arm are read on the same cases."""
import json
from pathlib import Path

COUNT = 20


def main():
    source = json.loads((Path(__file__).resolve().parent.parent / "search_backend" / "cases.json").read_text(encoding="utf-8"))
    Path(__file__).with_name("cases.json").write_text(json.dumps(source[:COUNT], indent=1) + "\n", encoding="utf-8")
    print(f"{COUNT} cases written")


if __name__ == "__main__":
    main()
