"""Rebuild cases.json for reading a person's open words: invented sayings, each with what has to be found in it, who said it, how sure they are and how many answers may be left to check.

An expected item is ``[kind, pattern, levels]``: ``kind`` is where it has to be (``line``: a thing to do or one of its values or ways; ``problem``; ``want``: the vision, what would be noticed or how to tell
that it works; ``any``), ``pattern`` a regular expression the answer has to match, ``levels`` the certainty levels that are right ("" for none). Everything expected was said by them, so it has to be
held as stated. ``forbid`` is a pattern no answer may match, ``checks`` the most answers that may be left to check, ``question`` a saying that only asks something (nothing is written), ``both``
two sayings that conflict (both have to reach the person), ``reasons`` the patterns of the reasons their words give for an answer (none is found where none is listed: a clause that only looks
like one is not a reason).

    python3 evaluation/read_open_words/build_cases.py

Standard library only."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
NONE, DECIDED, LEANING, GUESSING, SEVERAL = "", "Decided", "Leaning", "Guessing", "Between a few"


def case(name, words, expect=(), checks=2, **more):
    return dict({"id": "open-" + name, "words": words, "expect": [list(e) for e in expect], "checks": checks}, **more)


def cases():
    return [
        case("rambling", "Ugh, my evenings just vanish. I scroll for hours and then it's midnight and the kitchen is a mess. I'd love to have the dishes done before 8. Maybe I could put music on while I do them, not sure. "
             "I will set a timer for fifteen minutes after dinner. I'd know it's working if I wake up to a clear counter.",
             [("problem", r"scroll|evenings", [NONE]), ("line", r"dishes done before 8", [LEANING]), ("line", r"music", [GUESSING]), ("line", r"timer", [DECIDED, NONE]), ("want", r"clear counter", [NONE])]),
        case("very-short", "more reading. less phone.", [("any", r"reading", [NONE]), ("any", r"phone", [NONE])], checks=3),
        case("one-line", "I will walk the dog at 7 every morning.", [("line", r"walk the dog", [DECIDED, NONE]), ("line", r"\b7\b", [DECIDED, NONE])]),
        case("takes-it-back", "I want to run on Tuesdays and Saturdays. Actually no, Saturdays never work for me, make it Tuesdays and Sundays.", [("line", r"sundays", [DECIDED, NONE])], forbid=r"(?<!no, )tuesdays and saturdays"),
        case("conflicting", "I am going to get up at 6 every day. Then again, I really cannot get up before 8.", [], both=[r"\b6\b", r"\b8\b"]),
        case("kinds-of-unsure", "I'm thinking about learning Italian. Could be with an app, or a class, or my neighbour, I haven't decided which. I might practise at lunch.",
             [("line", r"italian", [GUESSING, NONE, LEANING]), ("line", r"app.*class.*neighbou?r", [SEVERAL]), ("line", r"lunch", [GUESSING])]),
        case("no-idea", "I want to save for a trip. I have no idea how much to put aside each month. I could cancel the streaming subscription.", [("want", r"save for a trip", [NONE]), ("line", r"cancel.*streaming", [GUESSING])]),
        case("a-group", "We want dinners together again. Our family hasn't sat down at the table in weeks because everyone eats at different times. We've decided: Sunday dinner at 6, and phones go in a basket.",
             [("problem", r"different times|sat down", [NONE]), ("line", r"sunday dinner", [DECIDED]), ("line", r"phones.*basket", [DECIDED])], forbid=r"\b(I|my)\b"),
        case("another-language", "Quiero dormir mejor. Me acuesto muy tarde porque veo series. Quizá apague la tele a las 10, no estoy seguro.",
             [("want", r"dormir mejor", [NONE]), ("problem", r"series|tarde", [NONE]), ("line", r"apag\w+ la tele", [GUESSING])], forbid=r"\b(sleep|series at night|television|better)\b"),
        case("only-a-question", "Do you know any good ways to stay focused while studying?", question=True, checks=0),
        case("a-list", "- drink a glass of water when I wake up\n- ten minutes of stretching\n- no coffee after 2",
             [("line", r"water", [NONE]), ("line", r"stretching", [NONE]), ("line", r"no coffee after 2", [NONE, DECIDED])]),
        case("typos", "i wnat to be on tiem for work. i always mis the bus becuase i get up lat. im gonna set my alrm for 6:30",
             [("problem", r"bus|get up", [NONE]), ("line", r"6:30", [DECIDED, LEANING, NONE]), ("want", r"on ti(em|me) for work", [NONE])]),
        case("middle-of-a-story", "So yesterday my sister and I were talking about her new flat and the paint colours, and somewhere in there I mentioned I've been meaning to call our dad every Friday at lunch, "
             "which she laughed at, and then we got back to curtains.", [("line", r"call (our )?dad", [NONE, LEANING]), ("line", r"friday", [NONE, LEANING])], forbid=r"curtain|paint|flat"),
        case("sure-and-not", "It's settled: I'm quitting energy drinks. I'd love to cycle to work too, but that's only an idea.",
             [("line", r"energy drinks", [DECIDED]), ("line", r"cycle to work", [GUESSING, LEANING])]),
        case("a-reason", "I'll be in bed by 11 on work nights, because I get up at 7.", [("line", r"bed by 11", [DECIDED, NONE])], reasons=[r"get up at 7"]),
        case("two-reasons", "I will swim on Saturdays since the pool is empty then. And I'll pack my bag the night before so that I can't talk myself out of it.",
             [("line", r"swim", [DECIDED, NONE]), ("line", r"pack", [DECIDED, NONE])], reasons=[r"pool is empty", r"talk myself out"], forbid=r"^(i can.t )?talk myself out"),
        case("no-reason", "I've been tired since I moved house, and I will read for twenty minutes at night. I have a new lamp now.",
             [("line", r"read for twenty minutes", [DECIDED, NONE])]),
    ]


if __name__ == "__main__":
    built = cases()
    (HERE / "cases.json").write_text(json.dumps(built, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(len(built), "cases")
