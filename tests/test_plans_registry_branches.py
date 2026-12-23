"""Branch search of the registry's reverse coupling (bead coding-harness-l54q).

A running bead whose change folder lives only on a pushed branch is not drift;
a running bead with no folder anywhere still is. Every test builds a temporary
work repository whose origin remote-tracking refs come from a second repository,
so no network and no real branch is touched.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import plans_registry  # noqa: E402
from _verdict import Level  # noqa: E402

TODAY = dt.date.today().isoformat()


def artefact(bead: str, body: str = "# Body\n") -> str:
    return (
        f"---\nstatus: draft\nimplementation_status: none\ndate: {TODAY}\n"
        f"last_reviewed: {TODAY}\nbead: {bead}\n---\n\n{body}"
    )


def git(cwd: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True)
    return done.stdout


class Lab:
    """A work repository (the checked tree) and a source repository standing in for origin."""

    def __init__(self, root: Path) -> None:
        self.work = root / "work"
        self.src = root / "src"
        for repo in (self.work, self.src):
            repo.mkdir()
            git(repo, "init", "-q", "-b", "main")
            (repo / ".gitkeep").write_text("", encoding="utf-8")
            git(repo, "add", ".gitkeep")
            git(repo, "commit", "-q", "-m", "root")
        self.root_commit = git(self.src, "rev-parse", "HEAD").strip()

    def branch(self, name: str, files: dict[str, str]) -> None:
        """A branch of the source repository holding exactly these files besides the root."""
        git(self.src, "checkout", "-q", "-B", name, self.root_commit)
        for rel, text in files.items():
            path = self.src / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        git(self.src, "add", "-A")
        git(self.src, "commit", "-q", "--allow-empty", "-m", f"branch {name}")

    def fetch(self) -> None:
        git(self.work, "fetch", "-q", str(self.src), "+refs/heads/*:refs/remotes/origin/*")

    def tree(self, files: dict[str, str]) -> None:
        for rel, text in files.items():
            path = self.work / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

    def tracker(self, running: list[str]) -> None:
        path = self.work / ".beads" / "issues.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        rows = [{"id": bead, "status": "in_progress"} for bead in running]
        rows.append({"id": "demo-open", "status": "open"})
        path.write_text("\n".join(json.dumps(row) for row in rows) + "\n", encoding="utf-8")


@pytest.fixture
def lab(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Lab:
    monkeypatch.setenv("GIT_AUTHOR_NAME", "t")
    monkeypatch.setenv("GIT_AUTHOR_EMAIL", "t@example.invalid")
    monkeypatch.setenv("GIT_COMMITTER_NAME", "t")
    monkeypatch.setenv("GIT_COMMITTER_EMAIL", "t@example.invalid")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    fixture = Lab(tmp_path)
    monkeypatch.setattr(plans_registry, "REPO", fixture.work)
    monkeypatch.setattr(plans_registry, "PLANS", fixture.work / "plans")
    monkeypatch.setattr(plans_registry, "INDEX", fixture.work / "plans" / "INDEX.md")
    return fixture


def run(fixture: Lab, *, branches: bool = True):
    """The registry verdict, with a current index so that only the coupling is in question."""
    plans = fixture.work / "plans"
    plans.mkdir(parents=True, exist_ok=True)
    (plans / "INDEX.md").write_text(plans_registry.render_index(), encoding="utf-8")
    return plans_registry.check(branches=branches)


def messages(verdict, level: Level) -> list[str]:
    return [f.message for f in verdict.at(level)]


def missing(verdict) -> list[str]:
    return [m for m in messages(verdict, Level.DRIFT) if "has no artefact under plans/changes/" in m]


def summary(verdict) -> list:
    return [f for f in verdict.at(Level.INFO) if "found only on branches" in f.message]


def test_branch_only_artefact_satisfies_running_bead(lab: Lab) -> None:
    lab.branch("lane", {"plans/changes/lane/spec.md": artefact("demo-lane")})
    lab.fetch()
    lab.tracker(["demo-lane"])
    verdict = run(lab)
    assert missing(verdict) == []
    assert messages(verdict, Level.BLOCK) == []


def test_missing_artefact_remains_drift(lab: Lab) -> None:
    lab.branch("lane", {"plans/changes/lane/spec.md": artefact("demo-lane")})
    lab.fetch()
    lab.tracker(["demo-lane", "demo-nowhere"])
    verdict = run(lab)
    assert missing(verdict) == ["Bead 'demo-nowhere' is 'in_progress' but has no artefact under plans/changes/"]


def test_branch_summary_counts_distinct_branch_only_beads(lab: Lab) -> None:
    lab.tree({"plans/changes/tree/spec.md": artefact("demo-tree")})
    two = artefact("demo-two")
    lab.branch("a", {"plans/changes/x/spec.md": two, "plans/changes/t/spec.md": artefact("demo-tree")})
    lab.branch("b", {"plans/changes/x/spec.md": two, "plans/changes/y/spec.md": artefact("demo-one")})
    lab.fetch()
    lab.tracker(["demo-tree", "demo-two", "demo-one", "demo-nowhere"])
    verdict = run(lab)
    found = summary(verdict)
    assert len(found) == 1
    assert found[0].message == "4 running beads checked, 2 found only on branches, 1 without artefact anywhere"
    assert missing(verdict) == ["Bead 'demo-nowhere' is 'in_progress' but has no artefact under plans/changes/"]


def test_no_remote_refs_preserves_tree_only_check(lab: Lab) -> None:
    lab.tracker(["demo-nowhere"])
    verdict = run(lab)
    assert missing(verdict) == ["Bead 'demo-nowhere' is 'in_progress' but has no artefact under plans/changes/"]
    infos = messages(verdict, Level.INFO)
    assert "1 running beads checked, 1 without artefact" in infos
    assert any("no origin remote-tracking branches" in m for m in infos)
    assert summary(verdict) == []


def _failing_git(monkeypatch: pytest.MonkeyPatch, fail_on: str | None) -> None:
    """Make the registry's Git calls fail: all of them, or only one subcommand."""
    real = subprocess.run

    def fake(cmd, *args, **kwargs):
        if cmd[0] == "git" and (fail_on is None or fail_on in cmd):
            if fail_on is None:
                raise FileNotFoundError("git")
            raise subprocess.CalledProcessError(128, cmd)
        return real(cmd, *args, **kwargs)

    monkeypatch.setattr(plans_registry.subprocess, "run", fake)


@pytest.mark.parametrize("fail_on", [None, "for-each-ref", "ls-tree", "cat-file"])
def test_git_read_failure_blocks_incomplete_search(lab: Lab, monkeypatch: pytest.MonkeyPatch, fail_on) -> None:
    lab.branch("aaa", {"plans/changes/a/spec.md": artefact("demo-a")})
    lab.branch("zzz", {"plans/changes/z/spec.md": artefact("demo-z")})
    lab.fetch()
    lab.tracker(["demo-a", "demo-z", "demo-nowhere"])
    _failing_git(monkeypatch, fail_on)
    verdict = run(lab)
    blocks = [m for m in messages(verdict, Level.BLOCK) if "Branch search incomplete" in m]
    assert len(blocks) == 1
    assert "3 running beads still unresolved" in blocks[0]
    assert missing(verdict) == []
    assert summary(verdict) == []
    assert not any("running beads checked" in m for m in messages(verdict, Level.INFO))


def test_git_read_failure_credits_completed_reads(lab: Lab, monkeypatch: pytest.MonkeyPatch) -> None:
    lab.branch("aaa", {"plans/changes/a/spec.md": artefact("demo-a")})
    lab.branch("zzz", {"plans/changes/z/spec.md": artefact("demo-z")})
    lab.fetch()
    lab.tracker(["demo-a", "demo-z", "demo-nowhere"])
    real = subprocess.run

    def fake(cmd, *args, **kwargs):
        if cmd[0] == "git" and "ls-tree" in cmd and "refs/remotes/origin/zzz" in cmd:
            raise subprocess.CalledProcessError(128, cmd)
        return real(cmd, *args, **kwargs)

    monkeypatch.setattr(plans_registry.subprocess, "run", fake)
    verdict = run(lab)
    blocks = [m for m in messages(verdict, Level.BLOCK) if "Branch search incomplete" in m]
    assert len(blocks) == 1
    assert "2 running beads still unresolved" in blocks[0]
    assert missing(verdict) == []


def test_incomplete_search_reports_malformed_files_already_read(lab: Lab, monkeypatch: pytest.MonkeyPatch) -> None:
    lab.branch("aaa", {"plans/changes/a/spec.md": "# No frontmatter\n"})
    lab.branch("zzz", {"plans/changes/z/spec.md": artefact("demo-z")})
    lab.fetch()
    lab.tracker(["demo-z"])
    real = subprocess.run

    def fake(cmd, *args, **kwargs):
        if cmd[0] == "git" and "ls-tree" in cmd and "refs/remotes/origin/zzz" in cmd:
            raise subprocess.CalledProcessError(128, cmd)
        return real(cmd, *args, **kwargs)

    monkeypatch.setattr(plans_registry.subprocess, "run", fake)
    verdict = run(lab)
    assert any("Branch search incomplete" in m for m in messages(verdict, Level.BLOCK))
    assert "1 branch files with absent or unreadable frontmatter ignored" in messages(verdict, Level.INFO)
    assert missing(verdict) == []
    assert summary(verdict) == []


def test_git_read_failure_in_a_non_repository_blocks(tmp_path: Path, monkeypatch) -> None:
    plain = tmp_path / "plain"
    plain.mkdir()
    monkeypatch.setattr(plans_registry, "REPO", plain)
    monkeypatch.setattr(plans_registry, "PLANS", plain / "plans")
    monkeypatch.setattr(plans_registry, "INDEX", plain / "plans" / "INDEX.md")
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
    plain_lab = Lab.__new__(Lab)
    plain_lab.work = plain
    plain_lab.tracker(["demo-nowhere"])
    verdict = run(plain_lab)
    assert any("Branch search incomplete" in m for m in messages(verdict, Level.BLOCK))
    assert missing(verdict) == []


def test_branch_scan_preserves_checkout_and_worktree(lab: Lab) -> None:
    lab.branch("lane", {"plans/changes/lane/spec.md": artefact("demo-lane")})
    lab.fetch()
    lab.tracker(["demo-lane"])
    run(lab)  # creates the generated index first, so that only the search itself can change the tree
    (lab.work / "scratch.txt").write_text("untracked\n", encoding="utf-8")
    (lab.work / ".gitkeep").write_text("modified\n", encoding="utf-8")
    before = (git(lab.work, "rev-parse", "--abbrev-ref", "HEAD"), git(lab.work, "status", "--porcelain"))
    run(lab)
    after = (git(lab.work, "rev-parse", "--abbrev-ref", "HEAD"), git(lab.work, "status", "--porcelain"))
    assert after == before
    assert (lab.work / "scratch.txt").read_text(encoding="utf-8") == "untracked\n"
    assert (lab.work / ".gitkeep").read_text(encoding="utf-8") == "modified\n"
    assert not (lab.work / "plans" / "changes" / "lane").exists()


def test_default_check_never_searches_branches(lab: Lab, monkeypatch: pytest.MonkeyPatch) -> None:
    lab.branch("lane", {"plans/changes/lane/spec.md": artefact("demo-lane")})
    lab.fetch()
    lab.tracker(["demo-lane"])

    def refuse(*_args, **_kwargs):
        raise AssertionError("an ordinary check must not read branches")

    monkeypatch.setattr(plans_registry.subprocess, "run", refuse)
    verdict = run(lab, branches=False)
    assert missing(verdict) == ["Bead 'demo-lane' is 'in_progress' but has no artefact under plans/changes/"]
    assert not any("branch" in f.message for f in verdict.findings)


def test_malformed_branch_frontmatter_is_counted_as_info(lab: Lab) -> None:
    bare = "# No header\n\nbead: demo-body\n"
    broken = "---\nbead: [\n---\n\n# Broken\n"
    lab.branch("a", {"plans/changes/x/spec.md": bare, "plans/changes/y/plan.md": broken})
    lab.branch("b", {"plans/changes/x/spec.md": bare})
    lab.fetch()
    lab.tracker(["demo-body"])
    verdict = run(lab)
    assert missing(verdict) == ["Bead 'demo-body' is 'in_progress' but has no artefact under plans/changes/"]
    assert messages(verdict, Level.BLOCK) == []
    counted = [m for m in messages(verdict, Level.INFO) if "branch files with absent or unreadable" in m]
    assert len(counted) == 1
    assert counted[0].startswith("3 branch files")


def test_branch_sample_is_sorted_and_bounded(lab: Lab) -> None:
    lab.branch("d", {"plans/changes/b1/spec.md": artefact("demo-b1")})
    lab.branch("a", {"plans/changes/b1/spec.md": artefact("demo-b1")})
    lab.branch(
        "b",
        {"plans/changes/b2/spec.md": artefact("demo-b2"), "plans/changes/b3/spec.md": artefact("demo-b3")},
    )
    lab.branch("c", {"plans/changes/b4/spec.md": artefact("demo-b4")})
    lab.branch("z", {"plans/changes/b5/spec.md": artefact("demo-b5")})
    lab.fetch()
    lab.tracker(["demo-b1", "demo-b2", "demo-b3", "demo-b4", "demo-b5"])
    verdict = run(lab)
    (found,) = summary(verdict)
    assert found.message.startswith("5 running beads checked, 5 found only on branches")
    assert "branch-only on: origin/a, origin/b, origin/b" in found.detail
    assert "origin/c" not in found.detail
    assert "origin/d" not in found.detail


def test_branch_scan_excludes_head_and_includes_main(lab: Lab) -> None:
    lab.branch("feature", {"plans/changes/f/spec.md": artefact("demo-f")})
    lab.branch("main", {"plans/changes/m/spec.md": artefact("demo-m")})
    lab.fetch()
    git(lab.work, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/feature")
    lab.tracker(["demo-f", "demo-m"])
    verdict = run(lab)
    (found,) = summary(verdict)
    assert "2 found only on branches" in found.message
    assert "branch-only on: origin/feature, origin/main" in found.detail
    assert "origin/HEAD" not in found.detail


def test_branch_artefacts_use_tree_frontmatter_semantics(lab: Lab) -> None:
    def header(*lines: str) -> str:
        return "---\n" + "\n".join(lines) + "\n---\n\n# Body\n"

    lab.branch(
        "sem",
        {
            "plans/changes/q/spec.md": header('bead: "demo-quoted"'),
            "plans/changes/e/spec.md": header('bead: "demo-\\x65scaped"'),
            "plans/changes/al/spec.md": header("base: &b demo-aliased", "bead: *b"),
            "plans/changes/mk/spec.md": header("defaults: &d", "  bead: demo-merged", "<<: *d"),
            "plans/changes/archive/old/spec.md": header("bead: demo-archived"),
            "plans/changes/body/spec.md": "# Only body\n\nbead: demo-bodyonly\n",
            "plans/changes/x/_note.md": header("bead: demo-underscore"),
            "plans/changes/INDEX.md": header("bead: demo-index"),
        },
    )
    lab.fetch()
    wanted = [
        "demo-quoted",
        "demo-escaped",
        "demo-aliased",
        "demo-merged",
        "demo-archived",
        "demo-bodyonly",
        "demo-underscore",
        "demo-index",
    ]
    lab.tracker(wanted)
    verdict = run(lab)
    still_missing = sorted(m.split("'")[1] for m in missing(verdict))
    assert still_missing == ["demo-bodyonly", "demo-index", "demo-underscore"]


CHANGES = "plans/changes"
ARCHIVE = "plans/changes/archive/2026-01-01-"


def record(
    status: str | None = "draft",
    bead: str = "demo-done",
    successor: object = None,
    implementation: str = "none",
    supersedes: object = None,
) -> str:
    """An artefact whose lifecycle fields are chosen; None leaves a field out."""
    fields = {
        "status": status,
        "implementation_status": implementation,
        "date": TODAY,
        "last_reviewed": TODAY,
        "bead": bead,
        "superseded_by": successor,
        "supersedes": supersedes,
    }
    lines = [f"{key}: {json.dumps(value)}" for key, value in fields.items() if value is not None]
    return "---\n" + "\n".join(lines) + "\n---\n\n# Body\n"


def replaced(successor: object = None, **fields) -> str:
    return record(status="superseded", successor=successor, **fields)


def settle_run(lab: Lab, files: dict[str, str]):
    """The verdict over these files with two closed beads and one open bead in the tracker."""
    lab.tree(files)
    rows = [
        {"id": "demo-done", "status": "closed"},
        {"id": "demo-also-done", "status": "closed"},
        {"id": "demo-open", "status": "open"},
    ]
    path = lab.work / ".beads" / "issues.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(row) for row in rows) + "\n", encoding="utf-8")
    return run(lab, branches=False)


def closed_lines(verdict) -> set[str]:
    return {m.split(":", 1)[0] for m in messages(verdict, Level.DRIFT) if "is closed in the export" in m}


def test_superseded_folder_with_existing_successor_is_settled(lab: Lab) -> None:
    new = f"{CHANGES}/new/spec.md"
    verdict = settle_run(
        lab,
        {
            new: record(bead="demo-open"),
            # an active and an archived folder, each with a sibling naming another closed bead
            f"{CHANGES}/old/spec.md": replaced(new),
            f"{CHANGES}/old/plan.md": record(bead="demo-also-done"),
            f"{ARCHIVE}older/spec.md": replaced(new),
            f"{ARCHIVE}older/plan.md": record(),
            # two steps, the first one pointing at a draft sibling of a replaced spec
            f"{CHANGES}/first/spec.md": replaced(f"{CHANGES}/second/plan.md"),
            f"{CHANGES}/second/spec.md": replaced(new),
            f"{CHANGES}/second/plan.md": record(),
            # the standing is the folder's spec, not the file pointed at
            f"{CHANGES}/byspec/spec.md": replaced(f"{CHANGES}/live/plan.md"),
            f"{CHANGES}/live/spec.md": record(status="accepted", bead="demo-open"),
            f"{CHANGES}/live/plan.md": replaced(bead="demo-open"),
            # a successor outside every change folder
            f"{CHANGES}/outside/spec.md": replaced("plans/specs/living.md"),
            "plans/specs/living.md": record(status="accepted", bead="demo-open"),
        },
    )
    assert closed_lines(verdict) == set()


def test_superseded_folder_without_pointer_remains_drift(lab: Lab) -> None:
    verdict = settle_run(
        lab,
        {
            f"{CHANGES}/old/spec.md": replaced(),
            f"{CHANGES}/old/plan.md": record(),
            f"{ARCHIVE}older/spec.md": replaced(),
            f"{ARCHIVE}older/plan.md": record(implementation="done"),
        },
    )
    assert closed_lines(verdict) == {
        f"{CHANGES}/old/spec.md",
        f"{CHANGES}/old/plan.md",
        f"{ARCHIVE}older/spec.md",
    }


@pytest.mark.parametrize("pointer", [[], {}, "", False, 0])
def test_falsy_supersession_pointer_is_reported(lab: Lab, pointer: object) -> None:
    path = f"{CHANGES}/old/spec.md"
    verdict = settle_run(lab, {path: replaced(pointer)})
    assert any(f"{path}: superseded_by points to" in m for m in messages(verdict, Level.BLOCK))
    assert path in closed_lines(verdict)


def test_null_and_absent_supersession_pointers_are_silent(lab: Lab) -> None:
    absent = f"{CHANGES}/absent/spec.md"
    null = f"{CHANGES}/null/spec.md"
    verdict = settle_run(
        lab, {absent: replaced(), null: replaced().replace("---\n\n# Body", "superseded_by: null\n---\n\n# Body")}
    )
    assert not any("superseded_by points to" in m for m in messages(verdict, Level.BLOCK))
    assert {absent, null} <= closed_lines(verdict)


def test_superseded_folder_with_missing_successor_remains_drift(lab: Lab) -> None:
    lab.tree({"notes/outside.md": record(bead="demo-open")})
    live = f"{CHANGES}/live/spec.md"
    pointers: dict[str, object] = {
        "missing": f"{CHANGES}/nowhere/spec.md",
        "unlisted": "notes/outside.md",
        "listed": [live],
        "self": f"{CHANGES}/self/plan.md",
        "ring-a": f"{CHANGES}/ring-b/spec.md",
        "ring-b": f"{CHANGES}/ring-a/spec.md",
        "draft-a": f"{CHANGES}/draft-b/plan.md",
        "draft-b": f"{CHANGES}/draft-a/plan.md",
        "back-a": f"{CHANGES}/back-b/spec.md",
        "back-b": f"{CHANGES}/back-a/plan.md",
        "dead-end": f"{CHANGES}/ended/spec.md",
        "bare": f"{CHANGES}/nospec/plan.md",
        "loose": "plans/specs/gone.md",
        "broken": f"{CHANGES}/unparseable/spec.md",
        "statusless": f"{CHANGES}/nostatus/spec.md",
        "unknown": f"{CHANGES}/oddstatus/spec.md",
    }
    files = {
        live: record(bead="demo-open"),
        f"{CHANGES}/ended/spec.md": replaced(bead="demo-open"),
        f"{CHANGES}/nospec/plan.md": replaced(bead="demo-open"),
        "plans/specs/gone.md": replaced(bead="demo-open"),
        f"{CHANGES}/unparseable/spec.md": "---\nstatus: [\n---\n\n# Broken\n",
        f"{CHANGES}/nostatus/spec.md": record(status=None, bead="demo-open"),
        f"{CHANGES}/oddstatus/spec.md": record(status="retired", bead="demo-open"),
    }
    expected = set()
    for name, pointer in pointers.items():
        for prefix in (f"{CHANGES}/", ARCHIVE):
            # the circles are built from active folders; every other case exists in both places
            if prefix == ARCHIVE and name.startswith(("self", "ring", "draft", "back")):
                continue
            files[f"{prefix}{name}/spec.md"] = replaced(pointer)
            files[f"{prefix}{name}/plan.md"] = record()
            expected |= {f"{prefix}{name}/spec.md", f"{prefix}{name}/plan.md"}
    verdict = settle_run(lab, files)
    assert closed_lines(verdict) == expected
    assert any("superseded_by points to" in m and "[" in m for m in messages(verdict, Level.BLOCK))


def test_only_superseded_spec_qualifies_folder(lab: Lab) -> None:
    new = f"{CHANGES}/new/spec.md"
    files = {
        new: record(bead="demo-open"),
        f"{CHANGES}/draft/spec.md": record(successor=new),
        f"{ARCHIVE}draft/spec.md": record(successor=new),
        f"{CHANGES}/accepted/spec.md": record(status="accepted", successor=new),
        f"{CHANGES}/nospec/plan.md": replaced(new),
        f"{CHANGES}/open/spec.md": replaced(new, bead="demo-open"),
        f"{CHANGES}/open/plan.md": record(),
        f"{CHANGES}/unknown/spec.md": replaced(new, bead="demo-unknown"),
        f"{CHANGES}/unknown/plan.md": record(),
    }
    verdict = settle_run(lab, files)
    assert closed_lines(verdict) == {
        f"{CHANGES}/draft/spec.md",
        f"{ARCHIVE}draft/spec.md",
        f"{CHANGES}/accepted/spec.md",
        f"{CHANGES}/nospec/plan.md",
        f"{CHANGES}/open/plan.md",
        f"{CHANGES}/unknown/plan.md",
    }


def test_superseded_folder_preserves_other_findings(lab: Lab) -> None:
    new = f"{CHANGES}/new/spec.md"
    verdict = settle_run(
        lab,
        {
            new: record(bead="demo-open"),
            f"{CHANGES}/old/spec.md": replaced(new),
            f"{CHANGES}/old/plan.md": record(implementation="done"),
            f"{CHANGES}/old/research.md": record(bead="demo-open", implementation="done"),
            f"{CHANGES}/old/design.md": record(bead="demo-unknown"),
        },
    )
    drift = messages(verdict, Level.DRIFT)
    assert closed_lines(verdict) == set()
    assert f"{CHANGES}/old/spec.md -> {new}: the supersession is not mutual" in drift
    assert f"{CHANGES}/old/plan.md: built and not archived" in drift
    assert any(m.startswith(f"{CHANGES}/old/research.md") and "is not closed in the export" in m for m in drift)
    assert any(m.startswith(f"{CHANGES}/old/design.md") and "does not appear in the tracker" in m for m in drift)


def supersedes_blocks(verdict) -> list[str]:
    return [m for m in messages(verdict, Level.BLOCK) if "supersedes points to" in m]


@pytest.mark.parametrize("pointer", [["x.md"], [], {"a": "x.md"}, {}, 5, 0, True, False, "", "a\0b"])
def test_supersedes_invalid_values_block_without_crashing(lab: Lab, pointer: object) -> None:
    bad = f"{CHANGES}/bad/spec.md"
    later = f"{CHANGES}/later/spec.md"
    files = {bad: record(supersedes=pointer), later: record(status="retired", bead="demo-open")}
    try:
        verdict = settle_run(lab, files)
    except TypeError as exc:
        pytest.fail(f"the check must complete for supersedes={pointer!r}, but raised: {exc}")
    assert supersedes_blocks(verdict) == [f"{bad}: supersedes points to '{pointer}', which does not exist"]
    assert any(m.startswith(f"{later}: status 'retired'") for m in messages(verdict, Level.BLOCK))
    # the artefact with the bad pointer keeps its later checks
    assert bad in closed_lines(verdict)


def test_supersedes_absent_and_null_are_silent(lab: Lab) -> None:
    absent = f"{CHANGES}/absent/spec.md"
    null = f"{CHANGES}/null/spec.md"
    explicit = record().replace("---\n\n# Body", "supersedes: null\n---\n\n# Body")
    assert "supersedes: null\n" in explicit
    verdict = settle_run(lab, {absent: record(), null: explicit})
    assert supersedes_blocks(verdict) == []
    assert {absent, null} <= closed_lines(verdict)


def test_supersedes_paths_resolve_from_repository_root(lab: Lab) -> None:
    lab.tree({"notes/target.md": "# Target\n"})
    existing = f"{CHANGES}/existing/spec.md"
    gone = f"{CHANGES}/gone/spec.md"
    long = f"{CHANGES}/long/spec.md"
    long_name = "notes/" + "x" * 300 + ".md"
    files = {
        existing: record(supersedes="notes/target.md"),
        gone: record(supersedes="notes/gone.md"),
        long: record(supersedes=long_name),
    }
    try:
        verdict = settle_run(lab, files)
    except OSError as exc:
        pytest.fail(f"the check must complete when a lookup raises, but raised: {exc}")
    assert supersedes_blocks(verdict) == [
        f"{gone}: supersedes points to 'notes/gone.md', which does not exist",
        f"{long}: supersedes points to '{long_name}', which does not exist",
    ]
    assert {existing, gone, long} <= closed_lines(verdict)


def test_search_skipped_when_nothing_unresolved(lab: Lab, monkeypatch: pytest.MonkeyPatch) -> None:
    lab.branch("lane", {"plans/changes/lane/spec.md": artefact("demo-lane")})
    lab.fetch()

    def refuse(*_args, **_kwargs):
        raise AssertionError("no branch search was due")

    monkeypatch.setattr(plans_registry.subprocess, "run", refuse)

    # the tracker is unavailable
    verdict = run(lab)
    assert not any("branch" in f.message.lower() for f in verdict.findings)

    # no bead is running
    lab.tracker([])
    verdict = run(lab)
    assert not any("branch" in f.message.lower() for f in verdict.findings)

    # every running bead has an artefact in the checked tree
    lab.tree({"plans/changes/tree/spec.md": artefact("demo-tree")})
    lab.tracker(["demo-tree"])
    verdict = run(lab)
    assert not any("branch" in f.message.lower() for f in verdict.findings)


def test_an_old_review_date_is_reported_and_turns_no_run_red(lab: Lab) -> None:
    """Only the calendar moved: named as INFO, also under `--strict` (maintainer, 2026-12-23)."""
    old = artefact("demo-open").replace(f"last_reviewed: {TODAY}", "last_reviewed: 2020-01-01")
    verdict = settle_run(lab, {f"{CHANGES}/aged/spec.md": old})
    named = [m for m in messages(verdict, Level.INFO) if "aged/spec.md: not reviewed for" in m]
    assert len(named) == 1, verdict.render()
    assert verdict.exit_code(strict=True) == 0, verdict.render()
