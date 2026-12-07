"""The stale-claim check (`scripts/stale_claims.py`, bead coding-harness-3npe).

Own repository, bare origin and stand-in tracker per case (`make_world`).
"""

from __future__ import annotations

import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "tests"))

import new_change  # noqa: E402
import stale_claims  # noqa: E402
from test_new_change_claims import OLD, PARK, YOUNG, World, git, make_world, stamp  # noqa: E402


@pytest.fixture
def world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> World:
    return make_world(tmp_path, monkeypatch)


def _claimed(world: World, bead: str, branch: str, since: datetime) -> None:
    notes = f"branch: {branch}\nin_progress_since: {stamp(since)}"
    world.bead(bead, "in_progress", assignee="tester", notes=notes)


def test_start_reports_stale_and_branchless_claims(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    now = datetime.now(UTC).replace(microsecond=0)
    world.branch("feat/exact", 168, now=now)
    world.branch("feat/young", 167.99, now=now)
    _claimed(world, OLD, "feat/exact", now - timedelta(days=30))
    _claimed(world, YOUNG, "feat/young", now - timedelta(days=30))
    world.bead(PARK, "in_progress", updated_at=stamp(now))
    report = stale_claims.assess(world.repo, now=now)
    assert {c.bead for c in report.stale} == {OLD, PARK}
    assert stale_claims.main([], root=world.repo) == 0
    out = capsys.readouterr().out
    assert OLD in out and PARK in out and "no branch recorded" in out


def test_wake_uses_same_stale_check(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    world.lane(OLD, 200)
    world.lane(YOUNG, 2)
    world.bead(PARK, "in_progress", updated_at=stamp(datetime.now(UTC)))
    assert stale_claims.main([], root=world.repo) == 0
    start = capsys.readouterr().out.strip().split("\n")
    assert stale_claims.main(["--wake"], root=world.repo) == 0
    wake = capsys.readouterr().out.strip().split("\n")
    assert wake[:-1] == start
    assert wake[-1] == "for the lane-watch.log summary line: stale claims: 2"


def test_failed_fetch_reports_cached_refs(world: World) -> None:
    world.lane(OLD, 200)
    git(world.repo, "remote", "set-url", "origin", str(world.repo / "gone"))
    report = stale_claims.assess(world.repo)
    assert any("cached refs" in n for n in report.notices)
    assert [c.bead for c in report.stale] == [OLD] and not report.errors


def test_incomplete_reads_are_visible(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    world = make_world(tmp_path, monkeypatch, bd=False)
    world.lane(OLD, 200)
    git(world.repo, "update-ref", "-d", "refs/remotes/origin/main")
    git(world.repo, "remote", "set-url", "origin", str(world.repo / "gone"))
    assert stale_claims.main([], root=world.repo) == 1
    out = capsys.readouterr().out
    assert "NOT READ: branch data" in out and "incomplete read" in out
    (world.repo / ".beads" / "issues.jsonl").unlink()
    assert stale_claims.main([], root=world.repo) == 1
    out = capsys.readouterr().out
    assert "NOT READ: tracker" in out and "incomplete read" in out


def test_missing_origin_branch_is_reported_immediately(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    world.lane(OLD, 500, push=False)
    world.lane(YOUNG, 1, push=False)
    report = stale_claims.assess(world.repo)
    assert {c.bead for c in report.claims if c.missing_branch} == {OLD, YOUNG}
    assert not report.stale
    assert "branch missing on origin: 2" in stale_claims.render(report)
    assert new_change.main(["--park", OLD]) == 2
    assert "branch missing on origin" in capsys.readouterr().out
    assert not world.writes()


def test_parking_opens_bead_and_records_branch(world: World) -> None:
    branch = world.lane(OLD, 5)
    assert new_change.main(["--park", OLD]) == 0
    record = world.records()[OLD]
    assert record["status"] == "open" and "parked" in record["labels"]
    assert f"branch: {branch} reason: " in record["notes"].split("\n")[-1]


def test_handover_comment_lists_lane_for_first_writer(world: World, capsys: pytest.CaptureFixture[str]) -> None:
    branch = world.lane(OLD, 5)
    comment = {"text": f"idle lane: {branch}", "created_at": stamp(datetime.now(UTC))}
    world.bead(OLD, "in_progress", **{**_without_id(world.records()[OLD]), "comments": [comment]})
    assert stale_claims.main([], root=world.repo) == 0
    out = capsys.readouterr().out
    assert "for the first writer to park" in out and f"- {OLD} · idle lane: {branch}" in out
    assert world.records()[OLD]["status"] == "in_progress" and not world.writes()


def _without_id(record: dict) -> dict:
    return {k: v for k, v in record.items() if k not in ("id", "status", "title")}


def test_tracker_source_and_export_fallback(world: World) -> None:
    export = world.repo / ".beads" / "issues.jsonl"
    export.parent.mkdir()
    export.write_text('{"id": "coding-harness-exp1", "status": "in_progress"}\n')
    world.bead(OLD, "in_progress")
    live = stale_claims.assess(world.repo)
    assert [c.bead for c in live.claims] == [OLD] and not live.notices
    (world.repo / "tools" / "bd").unlink()
    fallback = stale_claims.assess(world.repo)
    assert [c.bead for c in fallback.claims] == ["coding-harness-exp1"]
    assert any("may lag" in n for n in fallback.notices)
    assert fallback.claims[0].basis is None or fallback.claims[0].basis == "updated_at"
