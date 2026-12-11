#!/usr/bin/env python3
"""terminal_dispatch.py - the one macOS Terminal dispatch both launch paths share.

The fixed AppleScript and its `osascript` call moved unchanged out of
`scripts/stage2_session.py` (plans/changes/night-allow-list): the checked
Stage-2 session and the `/night` entry point (`scripts/night_session.py`) open
their windows through this module, and no second AppleScript exists. The
dispatch hands one prepared shell command line to Terminal as argv data —
never spliced into the script text — and reports whether Terminal accepted it;
acceptance is not a statement about the program Terminal starts.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

SCRIPT_NAME = "terminal-session.applescript"
OSASCRIPT_TIMEOUT = 30.0
# Terminal's input line takes 1,024 bytes including the terminating newline, so a typed command takes 1,023.
# The one owner of this bound: both launch paths inherit it, and tests read it from here.
TERMINAL_LINE_BYTES = 1024
TYPED_COMMAND_LIMIT = TERMINAL_LINE_BYTES - 1

# The fixed AppleScript source. The shell command arrives as argv data and is
# never spliced into this text, so prompt content cannot become AppleScript.
APPLESCRIPT = 'on run argv\ntell application "Terminal"\nactivate\ndo script (item 1 of argv)\nend tell\nend run\n'


def dispatch(terminal: str, script: Path, command: str, timeout: float = OSASCRIPT_TIMEOUT) -> tuple[bool, str]:
    """Hand the one command line to Terminal as argv data. Returns (accepted, why-not).

    A command over `TYPED_COMMAND_LIMIT` UTF-8 bytes is refused here, before `osascript` starts: Terminal would
    drop the excess and the shell would run a truncated line while the dispatch still read as accepted.
    """
    size = len(command.encode("utf-8", errors="surrogatepass"))
    if size > TYPED_COMMAND_LIMIT:
        return False, (
            f"the command is {size} UTF-8 bytes; Terminal takes at most {TYPED_COMMAND_LIMIT} per line "
            f"({TERMINAL_LINE_BYTES} with the newline), so nothing was dispatched"
        )
    try:
        done = subprocess.run(
            [terminal, str(script), command],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return False, f"osascript did not answer within {timeout:g}s"
    except OSError as error:
        return False, f"osascript could not be started ({error})"
    if done.returncode != 0:
        lines = (done.stderr or done.stdout or "").strip().splitlines()
        tail = lines[-1][:200] if lines else "no output"
        return False, f"osascript exited {done.returncode}: {tail}"
    return True, ""
