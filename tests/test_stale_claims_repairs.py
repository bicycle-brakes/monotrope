"""Review-loop repairs of the lane check and the lane entry point (bead coding-harness-3npe).

Every case builds its own repository (`make_world`); the fault each one plants is
named by its parameter id.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "tests"))

import bead_render  # noqa: E402
import new_change  # noqa: E402
import plans_registry as reg  # noqa: E402
import stale_claims  # noqa: E402
from test_new_change_claims import NEW, OLD, PARK, World, create, git, make_world, stamp  # noqa: E402


@pytest.fixture
def world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> World:
    return make_world(tmp_path, monkeypatch)


def _dead_pid() -> int:
    process = subprocess.Popen(["true"])
    process.wait()
    return process.pid


# ── one access point for the tracker state ──────────────────────────────────


def test_a_preset_render_decides_over_the_wrapper(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    world.bead(OLD, "in_progress")
    world.export.write_text(json.dumps({"id": PARK, "status": "in_progress"}) + "\n", encoding="utf-8")
    monkeypatch.setenv("BEAD_RENDER", str(world.export))
    report = stale_claims.assess(world.repo)
    assert [c.bead for c in report.claims] == [PARK], "the reader took a second path past the preset render"
    assert any("may lag" in n for n in report.notices)


@pytest.mark.parametrize("case", ["preset-read", "preset-opens-a-lane", "copy-is-not-read", "registry-same-render"])
def test_the_tracker_is_read_through_the_one_access_point(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, case: str
) -> None:
    world = make_world(tmp_path, monkeypatch, bd=False)
    if case == "preset-read":
        # A real export record always carries `updated_at`; without it the reader rightly reports the age as unread.
        world.bead(OLD, "in_progress", updated_at=stamp(datetime.now(UTC)))
        report = stale_claims.assess(world.repo)
        assert not report.errors and [c.bead for c in report.claims] == [OLD], report.errors
    elif case == "preset-opens-a-lane":
        assert create() == 0
        assert world.tree().is_dir()
    elif case == "copy-is-not-read":
        copy = world.repo / ".beads" / "issues.jsonl"
        copy.parent.mkdir()
        copy.write_text(world.export.read_text(), encoding="utf-8")
        monkeypatch.delenv("BEAD_RENDER")
        report = stale_claims.assess(world.repo)
        assert any("tracker not read" in e for e in report.errors), "a leftover copy was read as the tracker"
    else:
        seen: list[Path] = []
        real = new_change._scaffold

        def spy(*args):
            seen.append(reg._bead_export_path())
            return real(*args)

        monkeypatch.setattr(new_change, "_scaffold", spy)
        assert create() == 0
        assert seen == [world.export], "the registry read a copy of its own, not the access point's render"


def test_the_access_point_renders_the_named_checkout(world: World) -> None:
    try:
        path = bead_render.render_pfad(world.repo)
    except TypeError:
        pytest.fail("the access point cannot render the checkout it is asked about")
    assert NEW in path.read_text(encoding="utf-8")


# ── the record shape is not what this repository's fixture says it is ───────


@pytest.mark.parametrize(
    "fields",
    [
        {"notes": ["branch: feat/x"]},
        {"notes": {"text": "in_progress_since: 2026-01-01T00:00:00Z"}},
        {"labels": "parked"},
        {"labels": [{"name": "parked"}]},
        {"comments": [{"body": "idle lane: feat/x", "created_at": "2026-01-01T00:00:00Z"}]},
        {"comments": "idle lane: feat/x"},
        {"comment_count": 2},
        {"assignee": {"name": "tester"}},
    ],
    ids=[
        "notes-list",
        "notes-object",
        "labels-text",
        "labels-objects",
        "comment-other-key",
        "comments-text",
        "comments-not-exported",
        "assignee-object",
    ],
)
def test_an_unknown_record_shape_is_not_read_as_empty(
    world: World, capsys: pytest.CaptureFixture[str], fields: dict
) -> None:
    world.bead(OLD, "in_progress", **fields)
    try:
        code = stale_claims.main([], root=world.repo)
    except (AttributeError, TypeError) as exc:
        pytest.fail(f"the shape crashed the check instead of being named: {exc}")
    out = capsys.readouterr().out
    assert code == 1 and "expected shape" in out, out


def test_the_real_tracker_render_has_the_shape_the_check_reads() -> None:
    """The contract against the real tracker, not against the stand-in this change wrote."""
    try:
        path = bead_render.render_pfad()
    except (OSError, RuntimeError) as exc:
        pytest.skip(f"no tracker state measurable here: {exc}")
    records = reg._bead_records(path)
    if records is None or len(records) < 20:
        pytest.skip("no tracker with history to measure")
    assert stale_claims.shape_errors(records) == []
    rows = records.values()
    assert all(isinstance(r.get("updated_at"), str) for r in rows), "`updated_at` is not the field's name"
    assert any(isinstance(r.get("notes"), str) for r in rows), "`notes` is not the field's name"
    assert any(isinstance(r.get("assignee"), str) for r in rows), "`assignee` is not the field's name"


# ── claim ownership ─────────────────────────────────────────────────────────


def _as_session(monkeypatch: pytest.MonkeyPatch, session: str) -> None:
    monkeypatch.delenv("BEADS_ACTOR", raising=False)
    monkeypatch.delenv("BD_ACTOR", raising=False)
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", session)


@pytest.mark.parametrize("case", ["actor-names-the-session", "two-sessions-two-actors", "foreign-lane-not-parked"])
def test_a_claim_belongs_to_its_session(world: World, monkeypatch: pytest.MonkeyPatch, case: str) -> None:
    _as_session(monkeypatch, "session-a")
    assert create() == 0
    first = world.records()[NEW]["assignee"]
    if case == "actor-names-the-session":
        assert "session-a" in first, f"claimed as {first!r}"
        return
    world.bead(OLD)
    _as_session(monkeypatch, "session-b")
    if case == "two-sessions-two-actors":
        assert new_change.main(["other", "--bead", OLD]) == 0
        assert world.records()[OLD]["assignee"] != first
    else:
        world.limits(1)
        assert new_change.main(["other", "--bead", OLD, "--over-limit", "maintainer: go"]) == 2
        assert world.records()[NEW]["status"] == "in_progress", "another session's lane was parked"


# ── the exception is carried out only once the lane exists ──────────────────


@pytest.mark.parametrize("case", ["worktree-fails", "registry-block", "push-fails", "second-write", "claim-fails"])
def test_a_failed_open_does_not_leave_a_silent_exception(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], case: str
) -> None:
    world.limits(1)
    world.lane(OLD, 50)
    if case == "worktree-fails":
        (world.repo / ".claude").mkdir()
        (world.repo / ".claude" / "worktrees").write_text("not a directory\n", encoding="utf-8")
    elif case == "registry-block":
        monkeypatch.setattr(new_change, "_scaffold", lambda *_args: ["planted BLOCK"])
    elif case == "push-fails":
        git(world.repo, "remote", "set-url", "--push", "origin", str(world.repo / "no-such-remote"))
    elif case == "second-write":
        world.fail_on(f"update {NEW} --append-notes")
    else:
        world.fail_on("--claim")
    assert create("--over-limit", "maintainer: go") == 2
    out = capsys.readouterr().out
    if case == "second-write":
        assert f"NOT pushed: {OLD} is parked" in out, out
    elif case == "claim-fails":
        assert f"already carried out: {OLD} is parked" in out, out
    else:
        assert world.records()[OLD]["status"] == "in_progress", "a lane was parked for a lane that never opened"
        assert not world.writes()


# ── who is the first writer ─────────────────────────────────────────────────


def test_a_crashed_sessions_leftover_record_blocks_nothing(world: World) -> None:
    world.lane(OLD, 5)
    (Path.home() / ".claude" / "sessions" / f"{_dead_pid()}.json").write_text('{"pid": ', encoding="utf-8")
    assert new_change.main(["--park", OLD]) == 0


@pytest.mark.parametrize("case", ["no-registry-park", "no-registry-override", "no-git-dir", "record-without-kind"])
def test_only_a_clear_yes_is_the_first_writer(world: World, monkeypatch: pytest.MonkeyPatch, case: str) -> None:
    world.limits(1)
    world.lane(OLD, 300)
    sessions = Path.home() / ".claude" / "sessions"
    other = subprocess.Popen(["sleep", "60"])
    try:
        if case.startswith("no-registry"):
            sessions.rmdir()
        elif case == "no-git-dir":
            monkeypatch.setattr(new_change, "_common_dir", lambda _path: "")
        else:
            entry = {"pid": other.pid, "sessionId": "first", "cwd": str(world.repo)}
            (sessions / f"{other.pid}.json").write_text(json.dumps(entry), encoding="utf-8")
        if case == "no-registry-override":
            assert create("--over-limit", "maintainer: go") == 2
        else:
            assert new_change.main(["--park", OLD]) == 2
        assert not world.writes()
    finally:
        other.kill()
        other.wait()


# ── one bead, one lane; the scaffold commit holds the scaffold ──────────────


@pytest.mark.parametrize("extra", [(), ("--dry-run",)], ids=["open", "dry-run"])
def test_a_claimed_bead_gets_no_second_lane(
    world: World, capsys: pytest.CaptureFixture[str], extra: tuple[str, ...]
) -> None:
    world.bead(NEW, "in_progress", assignee="tester", notes="branch: feat/first")
    assert create(*extra) == 2
    assert "--resume" in capsys.readouterr().out
    assert not world.tree().exists() and not world.writes()


def test_the_scaffold_commit_leaves_staged_work_alone(world: World) -> None:
    branch = world.lane(PARK, 5, status="open")
    tree = world.tree("prk1")
    git(world.repo, "worktree", "add", "--quiet", str(tree), branch)
    (tree / "plans" / "changes" / "prk1").mkdir(parents=True)
    (tree / "plans" / "changes" / "prk1" / "research.md").write_text("scaffold\n", encoding="utf-8")
    (tree / "plans" / "INDEX.md").write_text("index\n", encoding="utf-8")
    (tree / "someone-elses.txt").write_text("staged\n", encoding="utf-8")
    git(tree, "add", "someone-elses.txt")
    assert new_change.main(["--resume", PARK]) == 0
    committed = git(tree, "show", "--name-only", "--format=", "HEAD").split()
    assert "plans/changes/prk1/research.md" in committed
    assert "someone-elses.txt" not in committed, "staged work was swept into the scaffold commit"


# ── the branch of a bead that records none ──────────────────────────────────


@pytest.mark.parametrize("case", ["file-in-archive", "archived-and-live", "only-archived"])
def test_an_archived_change_names_no_branch(world: World, case: str) -> None:
    world.bead(PARK, labels=["parked"])
    header = f"---\nbead: {PARK}\n---\n"
    changes = world.repo / "plans" / "changes"

    def write(relative: str) -> None:
        path = changes / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(header, encoding="utf-8")

    if case == "file-in-archive":
        write("archive/note.md")
        world.branch("feat/archive", 5)
    else:
        write("old/spec.md")
        write("archive/2026-01-01-old/spec.md")
        world.branch("feat/old", 5)
    if case == "archived-and-live":
        write("live/spec.md")
        world.branch("feat/live", 5)
        assert new_change.main(["--resume", PARK]) == 0
        assert "branch: feat/live" in world.records()[PARK]["notes"]
    else:
        assert new_change.main(["--resume", PARK]) == 2
        assert not world.writes()


def test_the_registry_start_time_is_read_as_utc(monkeypatch: pytest.MonkeyPatch) -> None:
    """The registry stores `procStart` in UTC (`hooks/session-scan.sh`), whatever the local zone is."""
    monkeypatch.setenv("TZ", "Asia/Tokyo")
    time.tzset()
    try:
        started = new_change._session_started({"procStart": "Thu Jan  1 00:00:00 2026"})
    finally:
        monkeypatch.undo()
        time.tzset()
    assert started == datetime(2026, 1, 1, tzinfo=UTC).timestamp()


# ── the lane limit has the default the spec names ───────────────────────────


@pytest.mark.parametrize(
    "content", [None, "", "# fill in\n", "lanes:\n"], ids=["missing", "empty", "comments", "blank"]
)
def test_an_unfilled_limit_file_means_three_lanes(world: World, content: str | None) -> None:
    limits = world.repo / "harness-limits.yaml"
    if content is None:
        limits.unlink()
    else:
        limits.write_text(content, encoding="utf-8")
    assert stale_claims.main([], root=world.repo) == 0
    for name in ("a1", "a2", "a3"):
        world.lane(f"coding-harness-{name}", 5)
    assert create() == 2, "the default of 3 does not hold"
    world.bead("coding-harness-a3", "closed")
    assert create() == 0


# ── another default branch and another remote name ──────────────────────────


@pytest.mark.parametrize("case", ["read", "age", "open", "park", "other-remote"])
def test_the_remote_and_its_default_branch_are_not_assumed(world: World, case: str) -> None:
    branch = world.lane(OLD, 200)
    git(world.repo, "push", "--quiet", "origin", "main:refs/heads/trunk")
    git(world.origin, "symbolic-ref", "HEAD", "refs/heads/trunk")
    git(world.repo, "push", "--quiet", "origin", ":main")
    git(world.repo, "remote", "set-head", "origin", "trunk")
    remote = "origin"
    if case == "other-remote":
        remote = "upstream"
        git(world.repo, "remote", "rename", "origin", remote)
    if case in ("read", "other-remote"):
        report = stale_claims.assess(world.repo)
        assert not report.errors, report.errors
        assert not report.claims[0].missing_branch
    elif case == "age":
        report = stale_claims.assess(world.repo)
        assert report.claims[0].basis == "commit"
    elif case == "open":
        assert create() == 0
        assert "feat/probe" in world.remote_branches()
    else:
        assert new_change.main(["--park", OLD]) == 0
        assert f"branch: {branch} reason: " in world.records()[OLD]["notes"]


# ── the check has callers ───────────────────────────────────────────────────


def _document(relative: str) -> str:
    path = REPO_ROOT / relative
    if not path.is_file():
        pytest.skip(f"{relative} does not travel (kit probe)")
    return path.read_text(encoding="utf-8")


@pytest.mark.parametrize(
    ("relative", "call"),
    [
        ("tools/claude-code/skills/handover/SKILL.md", "~/.claude/hooks/handover.sh claims"),
        ("docs/WORKFLOW.md", "python3 scripts/stale_claims.py --wake"),
        ("docs/WORKFLOW.md", "python3 scripts/new_change.py --park <bead>"),
        ("scripts/ci_gates.py", "tools/claude-code/hooks/beads-start.sh runs it at session start"),
    ],
    ids=["skill", "wake", "park", "gate-list"],
)
def test_the_procedures_call_the_check(relative: str, call: str) -> None:
    assert call in _document(relative)


def test_the_start_hook_reports_stale_claims(tmp_path: Path) -> None:
    import test_beads_start as start

    if not start.HOOK.is_file() or shutil.which("jq") is None:
        pytest.skip("the start hook does not travel (kit probe) or jq is missing")
    ns = start._project(tmp_path)
    for name in ("stale_claims.py", "plans_registry.py", "_verdict.py", "venv_guard.py"):
        shutil.copy(REPO_ROOT / "scripts" / name, ns.klon / "scripts" / name)
    row = {"id": OLD, "status": "in_progress", "updated_at": stamp(datetime.now(UTC))}
    ns.render.write_text(json.dumps(row) + "\n", encoding="utf-8")
    path = f"{Path(sys.executable).parent}{os.pathsep}{os.environ['PATH']}"
    done = start._start(ns, extra={"PATH": path, "PYTHONDONTWRITEBYTECODE": "1"})
    assert done.returncode == 0, done.stderr
    context = json.loads(done.stdout)["hookSpecificOutput"]["additionalContext"]
    assert "stale claims: 1" in context and OLD in context, context
