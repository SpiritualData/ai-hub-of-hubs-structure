"""Migration without loss, the regression guard on every registered prompt solution, and the ratchet on model call sites that skip the prompt path."""
import ast
from pathlib import Path

from hubofhubs.world.model_plumbing.solution_prompts import call_sites
from hubofhubs.world.model_plumbing.solution_prompts.migrate import FOLDER, guard, load_accounting, migration_check, segment, verify_accounting
from hubofhubs.world.model_plumbing.solution_prompts.records import prompt_solutions, repo_records

PACKAGE = Path(__file__).resolve().parents[4]
EXAMPLE = "read-how-sure-a-person-is-from-their-words"


def test_every_instruction_of_the_migrated_prompt_has_one_home_and_the_gate_passed():
    records = repo_records(PACKAGE)
    stored = load_accounting(EXAMPLE)
    assert verify_accounting(records, EXAMPLE, stored["old_prompt"], stored["homes"]) == [] and len(segment(stored["old_prompt"])) == len(stored["homes"])
    done = migration_check(records, EXAMPLE)
    assert done["ok"], done["problems"]
    assert stored["comparison"]["ok"] and stored["comparison"]["difference"] >= 0 and stored["comparison"]["cases"] >= 10


def test_a_lost_instruction_is_found_by_the_check_of_a_stored_migration():
    records = repo_records(PACKAGE)
    stored = load_accounting(EXAMPLE)
    lost = [h for h in stored["homes"] if h["unit"] != 1]
    assert any("unit 1 has no home" in p for p in verify_accounting(records, EXAMPLE, stored["old_prompt"], lost))


def test_every_registered_prompt_solution_passes_its_checks_so_a_changed_field_is_caught():
    records = repo_records(PACKAGE)
    ids = prompt_solutions(records)
    assert EXAMPLE in ids and "write-a-prompt-solution-spec" in ids
    for sid in ids:
        found = guard(records, sid)
        assert found["ok"], (sid, found["failed"])


def test_model_calls_that_skip_the_prompt_path_may_only_fall_in_number():
    """The ratchet: a site not in the recorded baseline must go through ``run_prompt`` or ``render`` with a prompt solution id; a migrated site leaves the baseline."""
    found = call_sites.scan(PACKAGE)
    result = call_sites.ratchet(found)
    assert not result["new"], f"model call sites that do not go through the prompt path (use run_prompt with a prompt solution id): {result['new']}"
    if result["migrated"]:       # a migrated site is progress, never a failure: the baseline is rewritten when someone next runs --write-baseline
        import warnings
        warnings.warn(f"baseline rows now routed through the prompt path (run `python -m hubofhubs.world.model_plumbing.solution_prompts.call_sites --write-baseline`): {result['migrated']}")


def test_the_scanner_tells_a_routed_site_from_an_unrouted_one(tmp_path):
    (tmp_path / "a.py").write_text("def routed(ask, records):\n    return run_prompt(records, 'pick-a-trip-length', {}, ask) and ask('x')\n\ndef bare(ask):\n    return ask('hello')\n\ndef sdk(client):\n    return client.messages.create(model='m')\n")
    (tmp_path / "b.py").write_text("import subprocess\n\ndef cli():\n    return subprocess.run(['claude', '-p'], input='x')\n\ndef dynamic(ask, records, sid):\n    run_prompt(records, sid, {}, ask)\n    return ask('y')\n")
    seen = {(f.file, f.function, f.kind) for f in call_sites.scan(tmp_path)}
    assert ("a.py", "routed", "not_through_path") not in seen and ("a.py", "bare", "not_through_path") in seen and ("a.py", "sdk", "not_through_path") in seen
    assert ("b.py", "cli", "not_through_path") in seen and ("b.py", "dynamic", "unknown_prompt_solution") in seen
    from hubofhubs.world.model_plumbing.solution_prompts.tests.support import records
    named = {(f.function, f.kind) for f in call_sites.scan(tmp_path, records())}
    assert ("routed", "not_a_prompt_solution") not in named        # pick-a-trip-length is a prompt solution of those records
    only = tmp_path / "c.py"
    only.write_text("def wrong(ask, records):\n    run_prompt(records, 'count-things', {}, ask)\n    return ask('z')\n")
    assert ("wrong", "not_a_prompt_solution") in {(f.function, f.kind) for f in call_sites.scan(tmp_path, records())}


FORMED = '''
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text
from shared import PROMPT, ending, forward

AT_IMPORT = brief_text("part_one")


def direct(ask, words):
    return ask(brief_text("part_one", {"words": words}))


def constant(ask):
    return ask(AT_IMPORT)


def local(ask, items):
    lines = [brief_text("part_one")]
    if items:
        lines.append(json.dumps(items))
    prompt = "\\n\\n".join(lines)
    return ask(prompt + ("\\n" + brief_text("part_two") if items else ""))


def form(words):
    return f"<words>\\n{words}\\n</words>\\n{brief_text('part_one')}"


def by_helper(ask, words):
    return ask(form(words))


def imported(ask):
    return ask(PROMPT) and ask(ending())


def answer(about):
    return {"about": about}


def no_seat():
    return answer("intent")


def passes_it_on(ask):
    def remembered(prompt):
        return ask(prompt)
    return remembered


def caller_from_records(ask):
    return forward(ask, brief_text("part_one"))
'''

WRITTEN = '''
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text
from shared import WORDS, forward

HEAD = "Say what they asked for."


def literal(ask):
    return ask("Say what they asked for.")


def constant(ask):
    return ask(HEAD)


def formatted(ask, words):
    return ask(HEAD.format(words=words))


def added_to_a_record(ask, again):
    return ask(brief_text("part_one") + (" Try once more." if again else ""))


def around_what_was_given(ask, words):
    return ask(f"Answer this: {words}")


def in_a_value(ask):
    return ask(brief_text("part_one", {"words": "nothing was said"}))


def appended(ask):
    lines = [brief_text("part_one")]
    lines.append("Be brief.")
    return ask("\\n".join(lines))


def form():
    return "Name one thing."


def by_helper(ask):
    return ask(form())


def imported(ask):
    return ask(WORDS)


def through_another(ask):
    return forward(ask, "Name one thing.")


def a_part_that_is_not_named(ask, part):
    return ask(brief_text(part))


def nothing_followed(ask, box):
    return ask(box.text())
'''

SHARED = '''
from hubofhubs.world.model_plumbing.solution_prompts.brief import brief_text

PROMPT = brief_text("part_one")
WORDS = "Say what they asked for."


def ending():
    return brief_text("part_two")


def forward(ask, prompt):
    return ask(prompt)
'''


def sites(tmp_path, debt=()):
    (tmp_path / "shared.py").write_text(SHARED)
    (tmp_path / "formed.py").write_text(FORMED)
    (tmp_path / "written.py").write_text(WRITTEN)
    return {(f.file, f.function) for f in call_sites.scan(tmp_path, debt=debt)}


def test_a_prompt_formed_from_records_or_given_by_the_caller_is_routed_and_one_written_in_code_is_not(tmp_path):
    seen = sites(tmp_path)
    assert {function for file, function in seen if file != "written.py"} == set()
    assert {function for file, function in seen if file == "written.py"} == {"literal", "constant", "formatted", "added_to_a_record", "around_what_was_given",
                                                                           "in_a_value", "appended", "by_helper", "imported", "through_another",
                                                                           "a_part_that_is_not_named", "nothing_followed"}


def test_a_site_recorded_as_debt_is_not_taken_away_by_passing_its_prompt_on(tmp_path):
    seen = sites(tmp_path, debt=[("shared.py", "forward", "ask")])
    assert ("shared.py", "forward") in seen
