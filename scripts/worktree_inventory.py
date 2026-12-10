#!/usr/bin/env python3
"""worktree_inventory.py - a read-only inventory of work not yet on origin (bead coding-harness-fbv8).

    python3 scripts/worktree_inventory.py [--repo PATH]

It names every local branch (except `main`, `master` and `backup/*`) that is absent from origin or
holds commits no advertised origin head holds, and every registered worktree - the primary checkout
included - with tracked changes or non-ignored untracked files. Origin is read fresh with one
`git ls-remote --heads origin`, never through an upstream or a remote-tracking ref.

Exit 0: everything measured and nothing at risk. Exit 1: work found. Exit 2: something could not be
measured; every other finding is still printed, and an unmeasured state is never reported as clean.

The inventory changes nothing: every git call runs with `GIT_OPTIONAL_LOCKS=0`, so not even an index's
stat cache is rewritten, and it fetches nothing - an advertised object missing locally is reported,
never guessed (the orchestrator runs `git fetch origin` first when exact counts matter).
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True  # a read-only run writes no bytecode either

import argparse  # noqa: E402
import os  # noqa: E402
import shlex  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
from collections.abc import Callable, Sequence  # noqa: E402
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))

import machine_facts  # noqa: E402
import run_report  # noqa: E402

GIT = shutil.which("git") or "git"
ORIGIN_SECONDS = 60
GIT_SECONDS = 120
EXCLUDED = ("main", "master")
BACKUP_PREFIX = "backup/"

# One git call: its arguments, the directory it runs in, a time limit and optional standard input.
Runner = Callable[[Sequence[str], Path, float, str | None], subprocess.CompletedProcess[bytes]]


class Unmeasured(Exception):
    """A required reading failed; the message says which and why."""


def default_run(
    args: Sequence[str], cwd: Path, timeout: float, stdin: str | None = None
) -> subprocess.CompletedProcess[bytes]:
    """The one launch of git: read-only settings, no prompt, no hooks, no lazy fetch, a time limit."""
    env = {
        **os.environ,
        "GIT_OPTIONAL_LOCKS": "0",
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_NO_LAZY_FETCH": "1",
        "LC_ALL": "C",
    }
    return subprocess.run(
        [GIT, "-C", str(cwd), "-c", "core.hooksPath=/dev/null", "-c", "core.fsmonitor=false", *args],
        input=stdin.encode("utf-8") if stdin is not None else None,
        capture_output=True,
        env=env,
        timeout=timeout,
        check=False,
    )


def git(run: Runner, cwd: Path, args: Sequence[str], *, timeout: float = GIT_SECONDS, stdin: str | None = None) -> str:
    """One git call's standard output, or Unmeasured with git's last stderr line."""
    try:
        done = run(args, cwd, timeout, stdin)
    except subprocess.TimeoutExpired as error:
        raise Unmeasured(f"git {args[0]} timed out after {int(timeout)} s") from error
    except OSError as error:
        raise Unmeasured(f"git {args[0]} could not run ({error})") from error
    if done.returncode != 0:
        lines = [line for line in os.fsdecode(done.stderr).splitlines() if line.strip()]
        reason = lines[-1].strip() if lines else "no message"
        raise Unmeasured(f"git {args[0]} failed (exit {done.returncode}): {reason}")
    return os.fsdecode(done.stdout)


def parse_heads(text: str) -> dict[str, str]:
    """The branch heads `git ls-remote --heads` advertised: name to hash."""
    heads: dict[str, str] = {}
    for line in text.splitlines():
        digest, _, ref = line.partition("\t")
        if digest and ref.startswith("refs/heads/"):
            heads[ref[len("refs/heads/") :]] = digest
    return heads


def local_branches(run: Runner, root: Path) -> dict[str, str]:
    listing = git(run, root, ["for-each-ref", "--format=%(objectname) %(refname)", "refs/heads"])
    branches: dict[str, str] = {}
    for line in listing.splitlines():
        digest, _, ref = line.partition(" ")
        if digest and ref.startswith("refs/heads/"):
            branches[ref[len("refs/heads/") :]] = digest
    return branches


def present_commits(run: Runner, root: Path, hashes: Sequence[str]) -> set[str]:
    """The advertised hashes the local object store holds as commits."""
    if not hashes:
        return set()
    out = git(run, root, ["cat-file", "--batch-check"], stdin="\n".join(hashes) + "\n")
    present = set()
    for line in out.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[1] == "commit":
            present.add(parts[0])
    return present


def branch_section(run: Runner, root: Path, lines: list[str]) -> tuple[bool, bool]:
    """Name the branches with work missing on origin. Returns (found, unmeasured)."""
    try:
        branches = local_branches(run, root)
    except Unmeasured as error:
        lines.append(f"branches: not measured ({error})")
        return False, True
    backups = sorted(name for name in branches if name.startswith(BACKUP_PREFIX))
    lane_branches = {
        name: digest for name, digest in sorted(branches.items()) if name not in EXCLUDED and name not in backups
    }
    try:
        heads = parse_heads(git(run, root, ["ls-remote", "--heads", "origin"], timeout=ORIGIN_SECONDS))
    except Unmeasured as error:
        lines.append(f"branches: not measured (origin cannot be read: {error})")
        if backups:
            lines.append(f"backup branches kept local, not counted: {len(backups)}")
        return False, True
    found = unmeasured = False
    try:
        advertised = sorted(set(heads.values()))
        present = present_commits(run, root, advertised)
    except Unmeasured as error:
        lines.append(f"branches: not measured (the advertised origin heads cannot be checked locally: {error})")
        return False, True
    missing_hashes = {digest for digest in advertised if digest not in present}
    unmeasured_own: set[str] = set()
    for name in lane_branches:
        own = heads.get(name)
        on_origin = "on origin" if own is not None else "absent on origin"
        if own is not None and own not in present:
            unmeasured = True
            unmeasured_own.add(own)
            reason = f"origin's {own[:12]} is not in the local store"
            lines.append(f"branch {name}: {on_origin}, count not measured ({reason})")
            continue
        stdin = f"refs/heads/{name}\n" + "".join(f"^{digest}\n" for digest in sorted(present))
        try:
            count = int(git(run, root, ["rev-list", "--count", "--stdin"], stdin=stdin).strip())
        except (Unmeasured, ValueError) as error:
            unmeasured = True
            lines.append(f"branch {name}: {on_origin}, count not measured ({error})")
            continue
        if count > 0:
            found = True
            lines.append(f"branch {name}: {on_origin}, {count} commits not on origin")
        elif own is None:
            lines.append(f"branch {name}: absent on origin, no commits missing")
    other_missing = len(missing_hashes - unmeasured_own)
    if other_missing:
        lines.append(
            f"note: {other_missing} advertised origin heads are not in the local store; counts are upper bounds"
            " (run `git fetch origin` first for exact counts)"
        )
    if backups:
        lines.append(f"backup branches kept local, not counted: {len(backups)}")
    return found, unmeasured


def status_counts(run: Runner, path: Path) -> tuple[int, int, bool]:
    """(tracked, untracked, venv link left out) of one worktree, from one NUL-separated status."""
    out = git(run, path, ["status", "--porcelain=v1", "-z", "--untracked-files=all", "--no-renames"])
    tracked = untracked = 0
    venv = False
    for entry in out.split("\0"):
        if not entry:
            continue
        if entry.startswith("?? "):
            if entry[3:] == ".venv" and (path / ".venv").is_symlink():
                venv = True
                continue
            untracked += 1
        elif not entry.startswith("!! "):
            tracked += 1
    return tracked, untracked, venv


def worktree_section(run: Runner, root: Path, lines: list[str], local: set[str]) -> tuple[bool, bool]:
    """Name every registered worktree holding work. Returns (found, unmeasured)."""
    try:
        records = machine_facts.worktree_records(git(run, root, ["worktree", "list", "--porcelain", "-z"]))
    except (Unmeasured, run_report.SourceError) as error:
        lines.append(f"worktrees: not measured ({error})")
        return False, True
    found = unmeasured = False
    for record in records:
        if "bare" in record:
            continue
        path = Path(record[0][len("worktree ") :])
        branch = next((a[len("branch refs/heads/") :] for a in record if a.startswith("branch refs/heads/")), None)
        shown = f"branch {branch}" if branch in local else "detached"
        label = f"worktree {shlex.quote(str(path))} ({shown})"
        if not path.is_dir():
            lines.append(f"{label}: registered, directory missing, not measured")
            continue
        try:
            tracked, untracked, venv = status_counts(run, path)
        except Unmeasured as error:
            unmeasured = True
            lines.append(f"{label}: not measured ({error})")
            continue
        if tracked or untracked:
            found = True
            lines.append(
                f"{label}: {tracked} tracked changes, {untracked} untracked files"
                + ("; .venv link not counted" if venv else "")
            )
    return found, unmeasured


def inventory(root: Path, run: Runner = default_run) -> tuple[list[str], int]:
    """The report lines and the exit code: 2 over 1 over 0."""
    lines = [f"work inventory of {shlex.quote(str(root))}"]
    try:
        local = set(local_branches(run, root))
    except Unmeasured:
        local = set()
    found_b, unmeasured_b = branch_section(run, root, lines)
    found_w, unmeasured_w = worktree_section(run, root, lines, local)
    if unmeasured_b or unmeasured_w:
        code, verdict = 2, "not measured"
    elif found_b or found_w:
        code, verdict = 1, "work found"
    else:
        code, verdict = 0, "clean"
    lines.append(f"result: {verdict} (exit {code})")
    return lines, code


def main(argv: Sequence[str] | None = None, run: Runner = default_run) -> int:
    parser = argparse.ArgumentParser(description="Read-only inventory of work not yet on origin.")
    parser.add_argument("--repo", default=".", help="a checkout of the repository (default: the current directory)")
    args = parser.parse_args(argv)
    lines, code = inventory(Path(args.repo).resolve(), run)
    print("\n".join(lines))
    return code


if __name__ == "__main__":
    sys.exit(main())
