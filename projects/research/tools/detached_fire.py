#!/usr/bin/env python3
"""detached_fire.py — DATED REPAIR 2026-11-23 (the ~02:30 host-death
incident: the OpenCode host session died overnight and killed all
three in-flight compute jobs as children of its background shells —
H035 at 347 CPU-min, P-S40 at 278, H051-P1 at 17, none landed).

Fire a compute job in its OWN SESSION (fork + os.setsid), immune to
harness/background-shell death: the job survives host restarts and
lands on disk; the next session finds the results at the turn-boundary
check or at resume (STATE.md 'How to resume'). macOS ships no
setsid(1), so the session detachment is done via Python's os.setsid
in the forked child.

Usage:  python3 tools/detached_fire.py <workdir> <nice-cmdline>
        <nice-cmdline> is executed by /bin/zsh -c and MUST contain
        its own output redirection (e.g.
        "python3 executor.py > run-output.txt 2>&1 < /dev/null").
"""
import os
import sys

workdir, cmdline = sys.argv[1], sys.argv[2]
pid = os.fork()
if pid == 0:
    # child: new session (detaches from the harness's process group),
    # then hand the command to a shell under nice 19.
    try:
        os.setsid()
    except OSError:
        pass  # already a session leader in some exec contexts
    os.chdir(workdir)
    os.execvp("/bin/zsh", ["zsh", "-c", f"nice -n 19 {cmdline}"])
# parent exits immediately; the caller's tool call returns now
sys.exit(0)
