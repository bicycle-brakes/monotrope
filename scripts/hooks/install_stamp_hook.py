#!/usr/bin/env python3
"""install_stamp_hook.py — keep the tracked pre-commit hook calling the stamp.

The repository runs its pre-commit hook from the tracked
`.beads/hooks/pre-commit` (Git resolves it through core.hooksPath). The call
line that stamps staged held documents lives outside the Beads managed
section, so `bd hooks install` may rewrite the file without carrying it. This
installer is the one writer of that call line: idempotent, never editing the
managed section, safe to run after every bootstrap and hook installation
(`tools/bd` does) and from lane setup.

    python3 scripts/hooks/install_stamp_hook.py                # install or repair
    python3 scripts/hooks/install_stamp_hook.py --root DIR     # another repository (tests)
    python3 scripts/hooks/install_stamp_hook.py --check        # verify, exit 1 if absent

Exit: 0 when the call line is (now) in place, 1 when --check found it
missing or the tracked hook cannot be read.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
HOOK_REL = Path(".beads/hooks/pre-commit")
BEGIN = "# --- BEGIN STAMP STAGED v1 ---"
END = "# --- END STAMP STAGED v1 ---"
BEADS_BEGIN = "# --- BEGIN BEADS INTEGRATION"
BLOCK_LINES = [
    BEGIN,
    "# Stamp the held documents this commit changes (scripts/hooks/stamp_staged.py)",
    "# before the tracker step. Kept outside the Beads managed section;",
    "# scripts/hooks/install_stamp_hook.py re-adds this block idempotently.",
    '_stamp_root="$(git rev-parse --show-toplevel 2>/dev/null)" || _stamp_root=""',
    "# A framework worktree (a rule line `venv:` in its Makefile) stamps with its own .venv.",
    '_stamp_framework=""',
    'if [ -n "$_stamp_root" ] && [ -f "$_stamp_root/Makefile" ]; then',
    '  while IFS= read -r _stamp_line || [ -n "$_stamp_line" ]; do',
    '    case "$_stamp_line" in',
    "      venv:=*|venv::=*) ;;",
    "      venv:*) _stamp_framework=1 ;;",
    "    esac",
    '  done <"$_stamp_root/Makefile"',
    "fi",
    'if [ -z "$_stamp_root" ] || [ ! -f "$_stamp_root/scripts/hooks/stamp_staged.py" ]; then',
    '  echo >&2 "stamp_staged: skipped — no repository root or no scripts/hooks/stamp_staged.py;'
    ' continuing without stamping"',
    'elif [ -n "$_stamp_framework" ]; then',
    '  if [ ! -f "$_stamp_root/.venv/bin/python" ] || [ ! -x "$_stamp_root/.venv/bin/python" ]; then',
    '    echo >&2 "stamp_staged: $_stamp_root/.venv/bin/python is missing or not executable;'
    ' run: make venv — commit refused"',
    "    exit 1",
    "  fi",
    '  "$_stamp_root/.venv/bin/python" "$_stamp_root/scripts/hooks/stamp_staged.py" || exit 1',
    "elif command -v python3 >/dev/null 2>&1; then",
    '  python3 "$_stamp_root/scripts/hooks/stamp_staged.py" || exit 1',
    "else",
    '  echo >&2 "stamp_staged: skipped — no python3; continuing without stamping"',
    "fi",
    END,
]


def has_invocation(text: str) -> bool:
    """The hook carries the installer's canonical block, byte for byte (the installer's own check).

    Criterion 14 is proven by behaviour, not by this function: tests/test_commit_hook_stamp.py::
    test_tracked_hook_calls_the_stamp commits through the real tracked hook (phase-6 P6-1).

    No reading of shell text: a stamping line inside `echo`, a string, `if false` or any other
    construct is not the canonical block, so the check cannot be talked into passing (phase-6
    P6-1 and R-2, one mechanism, one choke point). The block must also stand before the Beads
    managed section when there is one, so stamping runs before the tracker step.
    """
    lines = text.split("\n")
    width = len(BLOCK_LINES)
    starts = [i for i in range(len(lines) - width + 1) if lines[i : i + width] == BLOCK_LINES]
    if len(starts) != 1:
        return False
    beads = next((i for i, line in enumerate(lines) if line.startswith(BEADS_BEGIN)), None)
    return beads is None or starts[0] < beads


def with_stamp_block(text: str) -> str:
    """The hook text with exactly one canonical stamp block, outside the managed section."""
    lines = text.split("\n")
    if BEGIN in lines:
        start = lines.index(BEGIN)
        if END in lines[start:]:
            end = start + lines[start:].index(END) + 1
            lines[start:end] = BLOCK_LINES
        else:  # a truncated block: refuse rather than guess where it ended (the managed section may follow)
            raise ValueError(f"{BEGIN!r} has no {END!r}; repair the hook by hand")
        return "\n".join(lines)
    for i, line in enumerate(lines):
        if line.startswith(BEADS_BEGIN):
            lines[i:i] = [*BLOCK_LINES, ""]
            return "\n".join(lines)
    if lines and lines[-1] != "":
        lines.append("")
    lines.extend(BLOCK_LINES)
    return "\n".join(lines)


def _write_atomic(target: Path, text: str, executable: bool) -> None:
    tmp = target.with_name(f"{target.name}.stamp-new-{os.getpid()}")
    try:
        with tmp.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        mode = 0o755 if executable else 0o644
        tmp.chmod(mode)
        tmp.replace(target)
    finally:
        tmp.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="the repository whose hook is repaired")
    parser.add_argument("--check", action="store_true", help="only verify the call line; exit 1 when absent")
    args = parser.parse_args()
    hook = args.root.resolve() / HOOK_REL
    try:
        text = hook.read_text(encoding="utf-8") if hook.is_file() else None
    except (OSError, UnicodeDecodeError) as exc:
        print(f"install_stamp_hook: {hook}: cannot be read ({exc})", file=sys.stderr)
        return 1
    if args.check:
        if text is None:
            print(
                f"install_stamp_hook: {hook}: the tracked pre-commit hook is missing —"
                " run: python3 scripts/hooks/install_stamp_hook.py",
                file=sys.stderr,
            )
            return 1
        if not has_invocation(text):
            print(
                f"install_stamp_hook: {hook}: the staged stamping call is missing —"
                " run: python3 scripts/hooks/install_stamp_hook.py",
                file=sys.stderr,
            )
            return 1
        print(f"install_stamp_hook: {hook} calls the staged stamp")
        return 0
    if text is None:
        text = "#!/usr/bin/env sh\n"
    try:
        repaired = with_stamp_block(text)
    except ValueError as exc:
        print(f"install_stamp_hook: {hook}: {exc}", file=sys.stderr)
        return 1
    if repaired != text:
        try:
            hook.parent.mkdir(parents=True, exist_ok=True)
            _write_atomic(hook, repaired, executable=True)
        except OSError as exc:
            print(f"install_stamp_hook: {hook}: could not be written ({exc})", file=sys.stderr)
            return 1
        print(f"install_stamp_hook: wrote the staged stamping call into {hook}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
