"""While the opencode client owns the terminal, a logged warning, a raised error and a stray write to the error stream never reach the terminal (so never its input rows): the
record goes to a file in full and the transcript gets one short plain note, first sentence only."""
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5]))
from hubofhubs.the_consciousness.ai_session_experience.opencode_server.screen_log import keep_logs_off_the_screen  # noqa: E402


def test_nothing_reaches_the_terminal_and_the_transcript_gets_plain_notes(capfd, tmp_path):
    notes = []
    log_file = tmp_path / "session.log"
    restore = keep_logs_off_the_screen(lambda text: notes.append(text), str(log_file))
    try:
        logger = logging.getLogger("some.library.or.own")
        logger.warning("grep('AHOHS') stopped early (time budget) after 18027 files. pass a narrower scope")
        logger.warning("grep('AHOHS') stopped early (time budget) after 18027 files. pass a narrower scope")      # the same note is said once
        logger.info("assembly notice that is not a warning")
        logger.warning("kept in the file only", extra={"in_transcript": False})
        logger.error("The model call failed. Raw detail follows: Traceback ...")
        try:
            raise RuntimeError("a raised error that was caught and logged")
        except RuntimeError:
            logger.exception("Could not read the card store")
        sys.stderr.write("a stray write that would have been painted over the input rows\n")
        print("x", file=sys.stderr)
        for number in range(6):
            logger.warning("warning number %d about something else", number)
    finally:
        restore()
    seen = capfd.readouterr()
    assert seen.err == "" and seen.out == ""      # not one byte on the terminal
    assert notes[0] == "grep('AHOHS') stopped early (time budget) after 18027 files"      # first sentence, no time, level or logger name
    assert "The model call failed" in notes and "Could not read the card store" in notes
    assert not any("kept in the file only" in n or "WARNING" in n or "Traceback" in n for n in notes)
    assert notes.count("grep('AHOHS') stopped early (time budget) after 18027 files") == 1
    assert any(n.endswith(f"Details: {log_file}") and "more notice" in n for n in notes)      # the rest are counted in one closing line
    text = log_file.read_text(encoding="utf-8")
    assert "WARNING" in text and "kept in the file only" in text and "a stray write" in text and "Traceback" in text      # everything is in the file in full


def test_logging_and_the_error_stream_come_back_when_the_client_exits(capfd, tmp_path):
    before = sys.stderr
    handlers = list(logging.getLogger().handlers)
    keep_logs_off_the_screen(lambda text: None, str(tmp_path / "a.log"))()
    assert sys.stderr is before and logging.getLogger().handlers == handlers
