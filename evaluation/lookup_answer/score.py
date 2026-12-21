"""Scores a look-up-outside-information arm end to end: a factual question in, an answer and the pages it rests on out.

Cases are SimpleQA questions (``build_cases.py``), each with its gold answer and the URLs the dataset verified it against. The arm returns
``{"answer": text, "sources": [urls]}``.

Pass (written before any run): the answer is correct AND at least one cited source is from a gold source (the same host-and-path rule as search_backend/score.py).
Correct: the gold answer, lower-cased and reduced to letters and digits, occurs in the reduced answer; when the gold answer is a number the reduced answer must
contain it as a whole word. A refusal ("I could not find") is wrong. Both parts are reported in the note so an answer right from memory (no gold source cited) is visible.

What it does not see: a right answer from a source the dataset does not list fails the source part; a gold answer worded differently from the arm's (a date format, a
name order) fails the match. One check, 20 questions: differences of a few cases are noise.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from search_backend.score import from_gold_source  # noqa: E402

QUESTION_PROMPT = """Answer the question with a short, specific answer. Use only web results you have actually read; if you could not find it, say so in the answer.
Reply with only JSON: {{"answer": "<the answer, one short sentence>", "sources": ["<url of each page you relied on>"]}}.

Question: {question}"""


def reduce(text):
    return " ".join(re.findall(r"[a-z0-9]+", str(text).lower()))


def is_correct(answer, gold):
    got, want = reduce(answer), reduce(gold)
    if not want:
        return False
    return bool(re.search(rf"(?<![a-z0-9]){re.escape(want)}(?![a-z0-9])", got))


def parse_reply(text):
    body = re.sub(r"^```[a-z]*\n|\n```$", "", (text or "").strip())
    start, end = body.find("{"), body.rfind("}")
    try:
        data = json.loads(body[start:end + 1])
        return str(data.get("answer", "")), [str(u) for u in data.get("sources", []) if isinstance(u, str)]
    except ValueError:
        return body[:300], re.findall(r"https?://[^\s\"')>\]]+", body)


def score_case(fn, case):
    answer, sources = fn("answer", {"question": case["question"], "case": case})
    right = is_correct(answer, case["answer"])
    cited = next((u for u in sources if from_gold_source(u, case["gold_urls"])), None)
    ok = right and cited is not None
    note = "" if ok else f"{'right' if right else 'wrong'} answer; {'gold source cited' if cited else f'no gold source among {len(sources)} cited'}; got: {answer[:60]}"
    return dict(ok=ok, got=(f"right, cited {cited}" if ok else f"{'right' if right else 'wrong'}")[:60], note=note[:120])
