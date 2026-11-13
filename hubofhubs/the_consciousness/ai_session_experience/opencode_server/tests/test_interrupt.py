"""Ctrl+C while the opencode client runs is the person leaving: the process ends with no traceback, once or twice, and the resume command is still said. The host runs for real on
a pseudo-terminal with a stand-in client program that waits."""
import os
import pty
import select
import signal
import stat
import sys
import time
from pathlib import Path

import pytest

ROOT = str(Path(__file__).resolve().parents[5])
DRIVER = '''
import sys
sys.path.insert(0, {root!r})
from hubofhubs.the_consciousness.ai_session_experience.opencode_server.host import host_in_opencode
code = host_in_opencode(lambda where, tier="": None, {folder!r}, client={client!r}, mode="full", environ={{"PATH": "/usr/bin:/bin", "HOME": {folder!r}}},
                        command="ahohs work", resume="sess-1", say=print)
print("EXIT", code)
'''
CLIENT = "#!/usr/bin/env python3\nimport sys, time\nif '--version' in sys.argv:\n    print('2.2.7'); raise SystemExit(0)\nprint('CLIENT UP', flush=True)\ntime.sleep(60)\n"


def run_and_interrupt(tmp_path, times):
    client = tmp_path / "fake-client"
    client.write_text(CLIENT)
    client.chmod(client.stat().st_mode | stat.S_IEXEC)
    driver = tmp_path / "driver.py"
    driver.write_text(DRIVER.format(root=ROOT, folder=str(tmp_path), client=str(client)))
    pid, master = pty.fork()
    if pid == 0:
        os.execv(sys.executable, [sys.executable, str(driver)])
    out = b""
    deadline = time.time() + 20
    sent = 0
    while time.time() < deadline:
        ready, _, _ = select.select([master], [], [], 0.2)
        if ready:
            try:
                data = os.read(master, 65536)
            except OSError:
                break
            if not data:
                break
            out += data
        if b"CLIENT UP" in out and sent < times:
            os.kill(pid, signal.SIGINT)
            sent += 1
            time.sleep(0.05)
        if os.waitpid(pid, os.WNOHANG) != (0, 0):
            break
    try:
        while True:
            more = os.read(master, 65536)
            if not more:
                break
            out += more
    except OSError:
        pass
    return out.decode(errors="replace")


@pytest.mark.parametrize("times", [1, 2])
def test_ctrl_c_leaves_without_a_traceback_and_says_how_to_continue(tmp_path, times):
    text = run_and_interrupt(tmp_path, times)
    assert "CLIENT UP" in text, text[-500:]
    assert "Traceback" not in text and "KeyboardInterrupt" not in text, text[-800:]
    assert "Continue this session later, in this folder:" in text and "--resume sess-1" in text, text[-800:]
