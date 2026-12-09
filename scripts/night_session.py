#!/usr/bin/env python3
"""night_session.py - the checked entry point behind the installed /night command.

A person types `/night <message>` in a running Claude Code session inside a
matching checkout (tools/claude-code/commands/night.md; plans/changes/
night-allow-list). This script checks that checkout — the working directory's
Git origin must identify, by host, owner and repository name, one repository
the night fragment lists (SSH and HTTPS spellings are the same identity) — and
then dispatches a new macOS Terminal window through the one shared dispatch
(`scripts/terminal_dispatch.py`): the window changes to the invoking working
directory and starts the night launcher installed in the calling Claude Code
profile (`$CLAUDE_CONFIG_DIR/night.py`, else `~/.claude/night.py`) with the
caller's `CLAUDE_CONFIG_DIR` exported into the new shell and the message after
`--`, so the message is the first prompt of an interactive session and can
never be read as an option.

It refuses before any window opens: without a message, outside a matching
checkout, without an installed launcher, and without `osascript`. A Terminal
dispatch that is not accepted is reported as a failure. The child stays
interactive, and no foreign-model launch goes through this entry point: the
only thing it ever starts is the calling profile's own night launcher.
"""

from __future__ import annotations

import importlib.util
import json
import os
import shlex
import shutil
import sys
import tempfile
from pathlib import Path
from types import ModuleType

import terminal_dispatch

LAUNCHER_NAME = "night.py"
FRAGMENT_NAME = "night-settings.json"
USAGE = "usage: /night <message>"


def on_macos() -> bool:
    """Whether this machine dispatches to Terminal."""
    return sys.platform == "darwin"


def repository_launcher(path: Path) -> ModuleType:
    """The checkout's night launcher module: the one origin and fragment logic both entry points share."""
    spec = importlib.util.spec_from_file_location("night_launcher", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"the night launcher {path} cannot be loaded")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def message_from_argv(argv: list[str]) -> tuple[str | None, str | None]:
    """The start message: every word after `--` joined, else the words themselves.

    Returns (message, problem); the message is None when one is missing or
    blank, or when the entry point was handed options it does not take.
    """
    if "--" in argv:
        cut = argv.index("--")
        if argv[:cut]:
            return None, f"the entry point takes no options. {USAGE}"
        message = " ".join(argv[cut + 1 :])
    else:
        message = " ".join(argv)
    if not message.strip():
        return None, f"a start message is required. {USAGE}"
    return message, None


def installed_launcher() -> Path:
    """The night launcher of the calling profile: `$CLAUDE_CONFIG_DIR/night.py`, else `~/.claude/night.py`."""
    configured = os.environ.get("CLAUDE_CONFIG_DIR")
    return Path(configured) / LAUNCHER_NAME if configured else Path.home() / ".claude" / LAUNCHER_NAME


def terminal_command(root: Path, launcher: Path, config_dir: str | None, message: str) -> str:
    """One shell line: into the invoking directory, the caller's profile exported, the launcher after `--`.

    Every path and the message are quoted separately, so quotes, substitutions
    and newlines in them execute nothing extra. The assignment carries the
    caller's `CLAUDE_CONFIG_DIR` into the new Terminal shell, whose own
    environment is otherwise fresh; the `--` before the message keeps a prompt
    that begins with a hyphen prompt text.
    """
    parts = ["cd", shlex.quote(str(root)), "&&", "exec", "/usr/bin/env"]
    if config_dir is None:
        parts += ["-u", "CLAUDE_CONFIG_DIR"]
    else:
        parts.append(f"CLAUDE_CONFIG_DIR={shlex.quote(config_dir)}")
    parts += ["python3", shlex.quote(str(launcher)), "--", shlex.quote(message)]
    return " ".join(parts)


def main(argv: list[str] | None = None) -> int:
    """The /night dispatch: checked checkout, the shared dispatch, every refusal reported."""
    if os.environ.get("HARNESS_UNATTENDED") == "1":
        print("/night: unattended sessions cannot start another night session.", file=sys.stderr)
        return 2
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv == ["--stdin"]:
        raw = sys.stdin.read()
        argv = ["--", raw.removesuffix("\n")]
    message, problem = message_from_argv(argv)
    if problem is not None:
        print(f"/night: {problem}", file=sys.stderr)
        return 2
    if not on_macos():
        print("/night dispatches to macOS Terminal; this platform is not supported.", file=sys.stderr)
        return 2

    target = installed_launcher()
    fragment_path = target.parent / FRAGMENT_NAME
    if not target.is_file():
        print(
            f"/night: the night launcher {target} is not installed; run tools/claude-code/install.sh with CLAUDE_CONFIG_DIR={shlex.quote(str(target.parent))} first.",
            file=sys.stderr,
        )
        return 2
    here = Path.cwd()
    try:
        launcher = repository_launcher(target)
        root = launcher.project_root(here)
        fragment = json.loads(fragment_path.read_text(encoding="utf-8"))
        if not isinstance(fragment, dict):
            raise ValueError("the night settings fragment is not a JSON object")
        listed = launcher.repositories_from_fragment(fragment)
    except (OSError, ValueError, ImportError, AttributeError, SyntaxError) as error:
        print(f"/night: the night settings fragment {fragment_path} is unusable: {error}", file=sys.stderr)
        return 3

    identity = launcher.origin_identity(root)
    if identity is None or not launcher.repository_listed(identity, listed):
        shown = " ".join(identity) if identity else "not a Git checkout whose origin parses"
        print(
            "/night starts the night profile only in a matching checkout: the working directory's "
            "origin must name, by host, owner and repository name, one repository the night fragment "
            f"lists; here it is {shown}. No terminal was opened.",
            file=sys.stderr,
        )
        return 2

    terminal = shutil.which("osascript")
    if terminal is None:
        print("/night: osascript is not on PATH; dispatch needs macOS Terminal.", file=sys.stderr)
        return 2

    command = terminal_command(here, target, os.environ.get("CLAUDE_CONFIG_DIR"), message)
    with tempfile.TemporaryDirectory(prefix="claude-night-command-") as scratch:
        script = Path(scratch) / terminal_dispatch.SCRIPT_NAME
        script.write_text(terminal_dispatch.APPLESCRIPT, encoding="utf-8")
        accepted, detail = terminal_dispatch.dispatch(terminal, script, command)
    if not accepted:
        print(f"/night: Terminal dispatch failed: {detail}", file=sys.stderr)
        return 1
    print(
        f"/night: Terminal accepted the launch of the night profile in {here}; acceptance is not a "
        "statement about the launcher or the session - what follows shows in the new window."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
