"""Lanes: open, claim, park, resume and the two limits (`scripts/new_change.py`, bead coding-harness-3npe).

Every case builds its own repository with a bare origin, its own HOME and job
state, and a recording stand-in for `tools/bd` — never this repository's tracker.
`make_world` is shared with the stale-check and handover tests.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import jobs  # noqa: E402
import new_change  # noqa: E402
import plans_registry as reg  # noqa: E402
import stale_claims  # noqa: E402

NEW = "coding-harness-new1"
OLD = "coding-harness-old1"
YOUNG = "coding-harness-yng1"
PARK = "coding-harness-prk1"
PARK2 = "coding-harness-prk2"

FAKE_BD = """
import json, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
state = root / ".fake-bd.json"
args = sys.argv[1:]
with (root / ".fake-bd.log").open("a") as log:
    log.write(json.dumps(args) + "\\n")
fail = root / ".fake-bd-fail"
if fail.exists() and fail.read_text() in " ".join(args):
    print("refused by the fixture", file=sys.stderr)
    sys.exit(1)
beads = json.loads(state.read_text())
if args[0] == "export":
    Path(args[args.index("-o") + 1]).write_text("".join(json.dumps(r) + "\\n" for r in beads.values()))
elif args[0] == "update":
    record, rest = beads[args[1]], args[2:]
    flags = {}
    while rest:
        flag = rest.pop(0)
        flags[flag] = True if flag == "--claim" else rest.pop(0)
    if "--claim" in flags:
        if record.get("assignee") not in (None, "", flags["--actor"]):
            sys.exit(13)
        record["status"], record["assignee"] = "in_progress", flags["--actor"]
    if "--status" in flags:
        record["status"] = flags["--status"]
    if "--assignee" in flags:
        record["assignee"] = flags["--assignee"]
    labels = set(record.get("labels") or [])
    if "--add-label" in flags:
        labels.add(flags["--add-label"])
    labels.discard(flags.get("--remove-label"))
    record["labels"] = sorted(labels)
    if "--append-notes" in flags:
        record["notes"] = "\\n".join(x for x in (record.get("notes"), flags["--append-notes"]) if x)
    state.write_text(json.dumps(beads))
"""


def stamp(moment: datetime) -> str:
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


def git(cwd: Path, *args: str, env: dict | None = None) -> str:
    done = subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, env={**os.environ, **(env or {})}, check=False
    )
    assert done.returncode == 0, f"git {' '.join(args)}: {done.stderr}"
    return done.stdout.strip()


class World:
    def __init__(self, repo: Path, origin: Path, bd: bool) -> None:
        self.repo, self.origin, self.bd = repo, origin, bd
        # Without a tracker the state is a preset render, outside the repository (`BEAD_RENDER`).
        self.export = repo.parent / "render.jsonl"

    def limits(self, lanes: int) -> None:
        (self.repo / "harness-limits.yaml").write_text(f"lanes: {lanes}\n", encoding="utf-8")

    def records(self) -> dict[str, dict]:
        if self.bd:
            return json.loads((self.repo / ".fake-bd.json").read_text())
        lines = self.export.read_text().splitlines()
        return {row["id"]: row for row in map(json.loads, lines)}

    def bead(self, bead: str, status: str = "open", **extra: object) -> None:
        path = self.repo / ".fake-bd.json" if self.bd else self.export
        rows = self.records() if path.exists() else {}
        rows[bead] = {"id": bead, "status": status, "title": f"title of {bead}", **extra}
        if self.bd:
            path.write_text(json.dumps(rows))
        else:
            path.write_text("".join(json.dumps(r) + "\n" for r in rows.values()))

    def branch(self, name: str, hours: float, now: datetime | None = None, push: bool = True) -> None:
        """A branch with one commit of its own, committed `hours` ago."""
        when = stamp((now or datetime.now(UTC)) - timedelta(hours=hours))
        commit = git(
            self.repo,
            "commit-tree",
            "main^{tree}",
            "-p",
            "main",
            "-m",
            f"work on {name}",
            env={"GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when},
        )
        git(self.repo, "update-ref", f"refs/heads/{name}", commit)
        if push:
            git(self.repo, "push", "--quiet", "origin", name)

    def lane(self, bead: str, hours: float, push: bool = True, status: str = "in_progress", **extra: object) -> str:
        name = f"feat/{bead.rsplit('-', 1)[1]}"
        self.branch(name, hours, push=push)
        since = stamp(datetime.now(UTC) - timedelta(hours=hours + 1))
        fields: dict[str, object] = {"notes": f"branch: {name}\nin_progress_since: {since}"}
        if status == "in_progress":
            fields["assignee"] = "tester"
        else:
            fields["labels"] = ["parked"]
        self.bead(bead, status, **{**fields, **extra})
        return name

    def writes(self) -> list[list[str]]:
        log = self.repo / ".fake-bd.log"
        calls = [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
        return [c for c in calls if c[0] == "update"]

    def fail_on(self, text: str | None) -> None:
        path = self.repo / ".fake-bd-fail"
        if text is None:
            path.unlink(missing_ok=True)
        else:
            path.write_text(text)

    def tree(self, name: str = "probe") -> Path:
        return self.repo / ".claude" / "worktrees" / name

    def remote_branches(self) -> list[str]:
        return git(self.origin, "for-each-ref", "--format=%(refname:short)", "refs/heads").split()


def make_world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, bd: bool = True) -> World:
    repo, origin = tmp_path / "repo", tmp_path / "origin.git"
    repo.mkdir()
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "state"))
    monkeypatch.setenv("BEADS_ACTOR", "tester")
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    git(repo, "init", "--initial-branch=main", "--quiet")
    git(repo, "config", "user.email", "test@example.invalid")
    git(repo, "config", "user.name", "Test")
    git(repo, "config", "commit.gpgsign", "false")
    (repo / ".gitkeep").write_text("")
    git(repo, "add", "-A")
    git(repo, "commit", "--quiet", "-m", "fixture")
    git(repo, "init", "--bare", "--quiet", str(origin))
    git(repo, "remote", "add", "origin", str(origin))
    git(repo, "push", "--quiet", "origin", "main")
    (repo / "plans" / "changes").mkdir(parents=True)
    (repo / "plans" / "specs").mkdir()
    monkeypatch.setattr(reg, "REPO", repo)
    monkeypatch.setattr(reg, "PLANS", repo / "plans")
    monkeypatch.setattr(reg, "INDEX", repo / "plans" / "INDEX.md")
    world = World(repo, origin, bd)
    world.limits(3)
    # An empty session registry: this session is provably the only writer.
    (tmp_path / "home" / ".claude" / "sessions").mkdir(parents=True)
    if bd:
        monkeypatch.delenv("BEAD_RENDER", raising=False)
    else:
        monkeypatch.setenv("BEAD_RENDER", str(world.export))
    if bd:
        (repo / "tools").mkdir()
        tool = repo / "tools" / "bd"
        tool.write_text(f"#!{sys.executable}\n{FAKE_BD}")
        tool.chmod(0o755)
    world.bead(NEW)
    return world


@pytest.fixture
def world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> World:
    return make_world(tmp_path, monkeypatch)


def create(*extra: str) -> int:
    return new_change.main(["probe", "--bead", NEW, *extra])


def test_lane_creation_couples_claim_branch_and_folder(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    assert create() == 0
    assert (world.tree() / "plans" / "changes" / "probe" / "research.md").is_file()
    assert git(world.tree(), "branch", "--show-current") == "feat/probe"
    assert world.records()[NEW]["status"] == "in_progress"
    # Planted fault: the tracker refuses the claim — the call may not report success.
    world.bead(YOUNG)
    world.fail_on("--claim")
    capsys.readouterr()
    assert new_change.main(["other", "--bead", YOUNG]) == 2
    assert "failed" in capsys.readouterr().out
    assert world.records()[YOUNG]["status"] == "open"
    assert world.tree("other").is_dir()


def test_claim_note_records_branch_and_utc_time(world: World) -> None:
    assert create() == 0
    note = world.records()[NEW]["notes"]
    assert re.fullmatch(r"branch: feat/probe\nin_progress_since: \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", note), note
    assert len(world.writes()) == 1


def test_new_branch_is_pushed(world: World) -> None:
    assert create() == 0
    assert "feat/probe" in world.remote_branches()


def test_creation_commits_folder_and_index_before_push(world: World) -> None:
    assert create() == 0
    changed = git(world.origin, "show", "--name-only", "--format=%s", "feat/probe").split("\n")
    assert changed[0] == "docs(probe): open the change"
    assert {"plans/changes/probe/research.md", "plans/INDEX.md"} <= set(changed)


def test_both_limits_count_all_claims(world: World) -> None:
    world.limits(1)
    world.lane(OLD, 5, assignee="somebody-else")
    assert create() == 2, "the N cap was exceeded"
    assert not world.tree().exists()
    world.lane(PARK, 5, status="open")
    assert new_change.main(["--resume", PARK]) == 2, "a resume exceeded the N cap"
    assert world.records()[PARK]["status"] == "open"
    world.bead(OLD, "closed")
    world.lane(PARK2, 5, status="open")
    assert create() == 2, "the 2N cap was exceeded"
    world.bead(PARK2, "closed")
    assert create() == 0


def test_limit_refuses_and_names_parked_lanes(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    world.limits(1)
    world.lane(OLD, 5)
    world.lane(PARK, 5, status="open")
    assert create() == 2
    out = capsys.readouterr().out
    running, parked = out.split("In progress (1):", 1)[1].split("Parked (1):", 1)
    assert OLD in running and PARK not in running
    assert PARK in parked and OLD not in parked.split("BLOCK", 1)[0]


def test_unneeded_override_is_refused(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    world.lane(OLD, 500)
    assert create("--over-limit", "maintainer: yes") == 2
    assert "nothing to lift" in capsys.readouterr().out
    assert not world.tree().exists() and not world.writes()


def test_exception_is_single_use_and_records_reason(world: World) -> None:
    world.limits(1)
    world.lane(OLD, 50)
    assert create("--over-limit", "   ") == 2
    assert not world.writes()
    assert create("--over-limit", 'maintainer said "go"') == 0
    for bead in (NEW, OLD):
        assert 'reason: maintainer said "go"' in world.records()[bead]["notes"], bead
    world.bead(YOUNG)
    assert new_change.main(["later", "--bead", YOUNG]) == 2, "a later call inherited the exception"


def test_exception_parks_oldest_and_handover_shows_it(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    world.limits(2)
    world.lane(YOUNG, 10)
    world.lane(OLD, 300)
    assert create("--over-limit", "maintainer: urgent") == 0
    records = world.records()
    assert records[OLD]["status"] == "open" and "parked" in records[OLD]["labels"]
    assert records[YOUNG]["status"] == "in_progress"
    capsys.readouterr()
    assert stale_claims.main(["--handover"], root=world.repo) == 0
    shown = capsys.readouterr().out
    assert f"- {OLD} · title of {OLD} · parked: " in shown
    assert f"- {NEW} · over-limit: " in shown and "maintainer: urgent" in shown


def _running_job(cwd: Path) -> Path:
    record = jobs.new_record(jobs.new_job_id(), ["sleep", "60"], str(cwd), "unused.log")
    record.update(state="running", wrapper_pid=os.getpid(), wrapper_start=jobs.process_start(os.getpid()))
    path = jobs.state_dir() / f"{record['id']}.json"
    jobs.write_record(path, record)
    return path


def test_exception_stops_on_running_job_or_refused_write(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    world.limits(1)
    name = world.lane(OLD, 300)
    job = _running_job(world.tree(name.removeprefix("feat/")))
    assert create("--over-limit", "maintainer: go") == 2
    assert "no lane is eligible" in capsys.readouterr().out
    assert not world.writes() and not world.tree().exists()
    job.unlink()
    world.fail_on("--add-label")
    assert create("--over-limit", "maintainer: go") == 2
    assert world.records()[NEW]["status"] == "open" and world.records()[OLD]["status"] == "in_progress"
    assert not [w for w in world.writes() if "--claim" in w], "claimed although parking was refused"


def test_total_cap_override_does_not_park(world: World) -> None:
    world.limits(1)
    world.lane(PARK, 5, status="open")
    world.lane(PARK2, 5, status="open")
    before = {bead: world.records()[bead] for bead in (PARK, PARK2)}
    assert create("--over-limit", "maintainer: go") == 0
    assert {bead: world.records()[bead] for bead in (PARK, PARK2)} == before
    assert world.records()[NEW]["status"] == "in_progress"


def test_parking_and_exception_note_formats(world: World) -> None:
    world.limits(1)
    world.lane(OLD, 50)
    assert create("--over-limit", "maintainer: go") == 0
    moment = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ"
    old = world.records()[OLD]["notes"]
    assert re.search(rf"(?m)^parked: {moment} branch: feat/old1 reason: .+$", old), old
    assert re.search(rf"(?m)^over-limit: {moment} reason: maintainer: go$", old), old
    assert re.search(rf"(?m)^over-limit: {moment} reason: maintainer: go$", world.records()[NEW]["notes"])


def test_resume_reuses_branch_and_clears_parked(world: World) -> None:
    branch = world.lane(PARK, 5, status="open")
    tip = git(world.repo, "rev-parse", branch)
    assert new_change.main(["--resume", PARK]) == 0
    record = world.records()[PARK]
    assert record["status"] == "in_progress" and "parked" not in record["labels"]
    assert record["notes"].count(f"branch: {branch}") == 2
    assert git(world.tree("prk1"), "branch", "--show-current") == branch
    assert git(world.repo, "rev-parse", branch) == tip
    assert sorted(world.remote_branches()) == [branch, "main"]
    assert len(world.writes()) == 1


def test_park_branchless_bead(world: World) -> None:
    world.bead(OLD, "in_progress", assignee="tester")
    assert new_change.main(["--park", OLD]) == 0
    record = world.records()[OLD]
    assert record["status"] == "open" and "parked" in record["labels"] and record["assignee"] == ""
    assert "branch: no branch recorded" in record["notes"] and "feat/" not in record["notes"]


def test_resume_branchless_bead_requires_branch(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    world.bead(PARK, labels=["parked"])
    world.branch("feat/guess", 5)
    assert new_change.main(["--resume", PARK]) == 2
    assert "branch of coding-harness-prk1 is missing" in capsys.readouterr().out
    assert not world.writes()
    assert new_change.main(["--resume", PARK, "--branch", "feat/guess"]) == 0
    assert "branch: feat/guess" in world.records()[PARK]["notes"]


def test_non_first_writer_cannot_park_or_override(world: World) -> None:
    world.limits(1)
    world.lane(OLD, 300)
    other = subprocess.Popen(["sleep", "60"])
    try:
        sessions = Path.home() / ".claude" / "sessions"
        entry = {"pid": other.pid, "sessionId": "first", "cwd": str(world.repo), "kind": "interactive"}
        (sessions / f"{other.pid}.json").write_text(json.dumps(entry))
        assert new_change.main(["--park", OLD]) == 2
        assert create("--over-limit", "maintainer: go") == 2
        assert not world.writes()
        world.limits(3)
        assert create() == 0
        (write,) = world.writes()
        assert write[1] == NEW and "--claim" in write and write.count("--append-notes") == 1
    finally:
        other.kill()
        other.wait()


def test_missing_tracker_is_reported(tmp_path: Path, monkeypatch, capsys: pytest.CaptureFixture[str]) -> None:
    world = make_world(tmp_path, monkeypatch, bd=False)
    assert create() == 0
    out = capsys.readouterr().out
    assert "tracker write skipped" in out and "NOT claimed" in out and "claimed: " not in out
    assert world.records()[NEW]["status"] == "open"


def test_export_fallback_discloses_lag_and_skips_writes(
    tmp_path: Path, monkeypatch, capsys: pytest.CaptureFixture[str]
) -> None:
    world = make_world(tmp_path, monkeypatch, bd=False)
    world.limits(1)
    world.lane(OLD, 5)
    assert create() == 2, "the export did not hold the limit"
    assert not world.tree().exists()
    assert create("--over-limit", "maintainer: go") == 2, "the limit was bypassed without a tracker"
    capsys.readouterr()
    assert new_change.main(["--park", OLD]) == 0
    out = capsys.readouterr().out
    assert "may lag" in out and "NOT parked" in out
    world.limits(3)
    world.lane(PARK, 5, status="open")
    assert new_change.main(["--resume", PARK]) == 0
    out = capsys.readouterr().out
    assert "may lag" in out and "NOT claimed" in out
    world.export.unlink()
    assert create() == 2
    assert "missing or empty" in capsys.readouterr().out


def test_failed_claim_preserves_assets_and_resume_retries(world: World) -> None:
    world.fail_on("--claim")
    assert create() == 2
    assert (world.tree() / "plans" / "changes" / "probe" / "research.md").is_file()
    assert "feat/probe" in world.remote_branches()
    world.fail_on(None)
    assert new_change.main(["--resume", NEW]) == 0
    record = world.records()[NEW]
    assert record["status"] == "in_progress" and "branch: feat/probe" in record["notes"]


def test_failed_push_preserves_assets_and_resume_retries(world: World) -> None:
    git(world.repo, "remote", "set-url", "--push", "origin", str(world.repo / "no-such-remote"))
    assert create() == 2
    assert not world.writes(), "claimed although the push failed"
    assert (world.tree() / "plans" / "changes" / "probe" / "research.md").is_file()
    assert "feat/probe" not in world.remote_branches()
    git(world.repo, "config", "--unset", "remote.origin.pushurl")
    assert new_change.main(["--resume", NEW]) == 0
    assert "feat/probe" in world.remote_branches()
    assert world.records()[NEW]["status"] == "in_progress"
