"""The work inventory: what is not on origin, measured fresh and never guessed (bead coding-harness-fbv8).

Every case runs `scripts/worktree_inventory.py` against temporary repositories and a local bare origin;
nothing here touches a real remote. A failed reading is planted through the inventory's injected git
runner, so an unmeasured state is shown to be named and never reported clean.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import worktree_inventory  # noqa: E402

GIT = shutil.which("git")  # resolved before any test narrows the PATH


def git(cwd: Path, *args: str) -> str:
    done = subprocess.run(
        [
            GIT,
            *("-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"),
            *("-c", "maintenance.auto=false", "-c", "gc.auto=0"),
            *args,
        ],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )
    return done.stdout.strip()


def commit_file(repo: Path, name: str) -> str:
    (repo / name).write_text(name + "\n", encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "--quiet", "-m", name)
    return git(repo, "rev-parse", "HEAD")


def make_world(tmp_path: Path) -> tuple[Path, Path]:
    """A bare origin and a clean primary checkout on `main` that tracks `origin/main`."""
    origin = tmp_path / "origin.git"
    git(tmp_path, "init", "--quiet", "--bare", "-b", "main", str(origin))
    main = tmp_path / "main"
    git(tmp_path, "init", "--quiet", "-b", "main", str(main))
    for name in ("a.txt", "c.txt", "e.txt"):
        (main / name).write_text(name + "\n", encoding="utf-8")
    (main / ".gitignore").write_text("*.log\n", encoding="utf-8")
    git(main, "add", "-A")
    git(main, "commit", "--quiet", "-m", "init")
    git(main, "remote", "add", "origin", str(origin))
    git(main, "push", "--quiet", "origin", "main")
    git(main, "branch", "--set-upstream-to=origin/main", "main")
    return origin, main


def lane_branch(main: Path, name: str, commits: int, *, push: bool = False) -> None:
    """A local branch cut from `origin/main` (so its upstream is `origin/main`) with some commits."""
    git(main, "switch", "--quiet", "-c", name, "origin/main")
    for number in range(commits):
        commit_file(main, f"{name.replace('/', '-')}-{number}.txt")
    if push:
        git(main, "push", "--quiet", "origin", f"{name}:refs/heads/{name}")
    git(main, "switch", "--quiet", "main")


def push_from_other_clone(tmp_path: Path, origin: Path, branch: str) -> str:
    """Put a commit on origin that the primary checkout has never fetched."""
    other = tmp_path / f"other-{branch.replace('/', '-')}"
    git(tmp_path, "clone", "--quiet", str(origin), str(other))
    git(other, "switch", "--quiet", "-c", branch)
    digest = commit_file(other, "remote-only.txt")
    git(other, "push", "--quiet", "origin", branch)
    return digest


def test_inventory_uses_live_origin_not_upstream(tmp_path: Path) -> None:
    """Criterion 7: an origin/main upstream hides nothing, and a stale remote-tracking ref is not believed."""
    origin, main = make_world(tmp_path)
    lane_branch(main, "feat/x", 1)
    assert git(main, "rev-parse", "--abbrev-ref", "feat/x@{upstream}") == "origin/main"

    # Pushed, fetched, then removed on origin: refs/remotes/origin/feat/y still shows the old hash.
    lane_branch(main, "feat/y", 1, push=True)
    git(main, "fetch", "--quiet", "origin")
    git(origin, "update-ref", "-d", "refs/heads/feat/y")
    assert git(main, "rev-parse", "--verify", "refs/remotes/origin/feat/y")

    lines, code = worktree_inventory.inventory(main)
    assert "branch feat/x: absent on origin, 1 commits not on origin" in lines
    assert "branch feat/y: absent on origin, 1 commits not on origin" in lines, "a stale ref was believed"
    assert code == 1


def test_inventory_reports_missing_and_ahead_branches(tmp_path: Path) -> None:
    """Criterion 8: absent and ahead branches are named with their counts, worktree or not."""
    origin, main = make_world(tmp_path)
    lane_branch(main, "feat/ahead", 1, push=True)
    git(main, "switch", "--quiet", "feat/ahead")
    commit_file(main, "ahead-more.txt")
    git(main, "switch", "--quiet", "main")
    lane_branch(main, "feat/absent", 2)
    lane_branch(main, "feat/fresh", 0)
    # A commit origin holds under another name is not lost (S-4).
    lane_branch(main, "feat/safe", 1)
    git(main, "push", "--quiet", "origin", "feat/safe:refs/heads/backup/feat-safe-2026-12-10")
    # A local backup branch is counted on one line and never changes the result.
    lane_branch(main, "backup/old", 1)

    lines, code = worktree_inventory.inventory(main)
    assert "branch feat/ahead: on origin, 1 commits not on origin" in lines
    assert "branch feat/absent: absent on origin, 2 commits not on origin" in lines
    assert "branch feat/fresh: absent on origin, no commits missing" in lines
    assert "branch feat/safe: absent on origin, no commits missing" in lines
    assert not any(line.startswith("branch backup/") for line in lines)
    assert "backup branches kept local, not counted: 1" in lines
    assert code == 1

    # With the ahead and absent branches published, nothing is at risk any more.
    git(main, "push", "--quiet", "origin", "feat/ahead", "feat/absent")
    lines, code = worktree_inventory.inventory(main)
    assert code == 0, lines


def test_inventory_counts_tracked_and_untracked_work(tmp_path: Path) -> None:
    """Criterion 9: the two counts are separate, per file, and ignored files and the `.venv` link do not count."""
    origin, main = make_world(tmp_path)
    lane = tmp_path / "lane"
    git(main, "worktree", "add", "--quiet", "-b", "feat/lane", str(lane), "main")
    git(main, "push", "--quiet", "origin", "feat/lane")

    (lane / "a.txt").write_text("edited\n", encoding="utf-8")  # ` M`: one
    git(lane, "mv", "c.txt", "d.txt")  # a rename counts as a deletion plus an addition: two
    (lane / "e.txt").write_text("staged\n", encoding="utf-8")
    git(lane, "add", "e.txt")
    (lane / "e.txt").write_text("staged, then edited\n", encoding="utf-8")  # `MM`: one
    (lane / "newdir").mkdir()
    for number in range(3):
        (lane / "newdir" / f"{number}.txt").write_text("new\n", encoding="utf-8")  # three untracked files
    (lane / "loose.txt").write_text("loose\n", encoding="utf-8")  # one more
    (lane / "ignored.log").write_text("ignored\n", encoding="utf-8")  # ignored: not counted
    (lane / ".venv").symlink_to(main)  # a lane's own link: not work

    lines, code = worktree_inventory.inventory(main)
    expected = "(branch feat/lane): 4 tracked changes, 4 untracked files; .venv link not counted"
    named = [line for line in lines if line.startswith("worktree ")]
    assert len(named) == 1 and named[0].endswith(expected) and str(lane.resolve()) in named[0], lines
    assert code == 1


def failing(command: str, *, code: int = 128, message: str = "fatal: planted failure") -> worktree_inventory.Runner:
    """The default runner, except that `command` fails."""

    def run(args, cwd, timeout, stdin=None):  # noqa: ANN001, ANN202
        if args[0] == command:
            return subprocess.CompletedProcess(list(args), code, b"", (message + "\n").encode())
        return worktree_inventory.default_run(args, cwd, timeout, stdin)

    return run


def test_inventory_reports_unmeasurable_state(tmp_path: Path) -> None:
    """Criterion 10: an unreadable origin, a missing object or an unreadable status is named and exits 2."""
    origin, main = make_world(tmp_path)
    (main / "dirty.txt").write_text("work\n", encoding="utf-8")

    # Origin unreadable: named, exit 2, and the dirty worktree is still printed.
    lines, code = worktree_inventory.inventory(main, failing("ls-remote"))
    assert any("not measured (origin cannot be read" in line for line in lines), lines
    assert any("0 tracked changes, 1 untracked files" in line for line in lines), "a finding was withheld"
    assert code == 2

    # A timeout of ls-remote is the same state.
    def slow(args, cwd, timeout, stdin=None):  # noqa: ANN001, ANN202
        if args[0] == "ls-remote":
            raise subprocess.TimeoutExpired(list(args), timeout)
        return worktree_inventory.default_run(args, cwd, timeout, stdin)

    lines, code = worktree_inventory.inventory(main, slow)
    assert any("timed out after 60 s" in line for line in lines), lines
    assert code == 2

    # A status that fails on an existing directory.
    lines, code = worktree_inventory.inventory(main, failing("status"))
    assert any("not measured (git status failed" in line for line in lines), lines
    assert code == 2
    (main / "dirty.txt").unlink()

    # The branch's own same-named origin head is not in the local store: count not measured.
    git(main, "branch", "feat/remote", "main")
    push_from_other_clone(tmp_path, origin, "feat/remote")
    lines, code = worktree_inventory.inventory(main)
    assert any(line.startswith("branch feat/remote: on origin, count not measured") for line in lines), lines
    assert code == 2


def test_inventory_exit_codes(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Criterion 11 and S-1, S-15: 0 clean, 1 work found, 2 unmeasured; a missing queue head only bounds counts."""
    origin, main = make_world(tmp_path)
    assert worktree_inventory.main(["--repo", str(main)]) == 0
    assert "result: clean (exit 0)" in capsys.readouterr().out

    # A stale registration whose directory is gone is named and changes nothing.
    gone = tmp_path / "gone"
    git(main, "worktree", "add", "--quiet", "-b", "feat/gone", str(gone), "main")
    git(main, "push", "--quiet", "origin", "feat/gone")
    shutil.rmtree(gone)
    assert worktree_inventory.main(["--repo", str(main)]) == 0
    assert "registered, directory missing, not measured" in capsys.readouterr().out

    (main / "work.txt").write_text("work\n", encoding="utf-8")
    assert worktree_inventory.main(["--repo", str(main)]) == 1
    (main / "work.txt").unlink()

    # An advertised head this clone never fetched leaves the exit at 1 with upper bounds, not 2.
    push_from_other_clone(tmp_path, origin, "queue/1")
    lane_branch(main, "feat/x", 2)
    assert worktree_inventory.main(["--repo", str(main)]) == 1
    out = capsys.readouterr().out
    assert "branch feat/x: absent on origin, 2 commits not on origin" in out
    assert "1 advertised origin heads are not in the local store; counts are upper bounds" in out

    # Unmeasured outranks work found.
    assert worktree_inventory.main(["--repo", str(main)], failing("ls-remote")) == 2


def snapshot(origin: Path, main: Path) -> dict[str, bytes | str]:
    """Everything the inventory must leave alone: refs, every worktree's index and files, origin's refs."""
    state: dict[str, bytes | str] = {
        "refs": git(main, "for-each-ref"),
        "worktrees": git(main, "worktree", "list", "--porcelain"),
        "origin": git(origin, "for-each-ref"),
        "head": git(main, "rev-parse", "HEAD"),
    }
    for line in git(main, "worktree", "list", "--porcelain").splitlines():
        if not line.startswith("worktree "):
            continue
        path = Path(line[len("worktree ") :])
        index = Path(git(path, "rev-parse", "--path-format=absolute", "--git-path", "index"))
        state[f"index {path}"] = index.read_bytes()
        for file in sorted(path.iterdir()):
            if file.is_file() and not file.is_symlink():
                state[f"file {file}"] = file.read_bytes()
    state["git dir"] = "\n".join(sorted(p.name for p in (main / ".git").iterdir()))
    return state


def test_inventory_is_read_only(tmp_path: Path) -> None:
    """Criterion 12: refs, every worktree's index and files, and origin stay byte-identical."""
    origin, main = make_world(tmp_path)
    lane = tmp_path / "lane"
    git(main, "worktree", "add", "--quiet", "-b", "feat/lane", str(lane), "main")
    lane_branch(main, "feat/local", 1)
    (lane / "untracked.txt").write_text("work\n", encoding="utf-8")
    # A tracked file whose stat data changed but not its content: a plain `git status` would refresh the index.
    for repo in (main, lane):
        os.utime(repo / "a.txt", (1_000_000_000, 1_000_000_000))
    before = snapshot(origin, main)
    lines, code = worktree_inventory.inventory(main)
    assert code == 1, lines
    assert snapshot(origin, main) == before
