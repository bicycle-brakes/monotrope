"""This repository's own adoption day (ADR 0014) and its own anchor demand (S-26).

The cases assert the day this repository adopted a gate, and that its configured
commit-identity anchor resolves, so they stay here: no manifest rule lets them
travel, and a repository that records its own days and its own window keeps its
own cases (ADR 0014, spec commit-identity criterion 14).
"""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "tests"))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "kit"))
import adoption  # noqa: E402
import probe  # noqa: E402
import test_repo_settings  # noqa: E402

# The call that applies the anchor demand to this repository's own record; built in two
# parts so this file's own source is found by the reading below and nowhere else by accident.
THIS_REPOSITORYS_DEMAND = "ci_anchor_findings" + "(REPO_ROOT)"


def test_this_repository_adopted_the_gate_on_2026_10_08() -> None:
    assert adoption.adopted_on(REPO_ROOT, "interview-minimums") == date(2026, 10, 8)


def test_this_repository_adopted_question_context_on_2026_10_15() -> None:
    assert adoption.adopted_on(REPO_ROOT, "question-context") == date(2026, 10, 15)


def test_this_repositorys_configured_anchor_resolves() -> None:
    """This repository's own demand on its configured anchor (criterion 14, S-18).

    The history check skips while no anchor stands, so it could vanish unnoticed;
    this case is the one that must not. It never skips: a record without the anchor
    is a finding here (review row L1-11; the anchor stands in
    `decisions/adoption.yaml` since 2026-12-05, decisions.md#Q-4).
    """
    findings = test_repo_settings.ci_anchor_findings(REPO_ROOT)
    assert findings == [], "\n".join(findings)


def test_the_anchor_demand_stays_home_and_the_manifest_says_what_travels() -> None:
    """Review row L2-4, refuted by: the record claims the kit leaves home what it ships.

    The function `ci_anchor_findings` travels with `tests/test_repo_settings.py`
    (`mechanismus`): it builds its own trees in its tests and holds in a probe copy. What
    stays home is the demand on this repository's record — every call of it on
    `REPO_ROOT` stands in a `bestand` file (S-26). The manifest's reason for the file it
    travels in names the RB-P4 history reading, and no longer says the file checks only
    invented API answers.
    """
    callers = [
        path.relative_to(REPO_ROOT).as_posix()
        for path in sorted((REPO_ROOT / "tests").glob("test_*.py"))
        if THIS_REPOSITORYS_DEMAND in path.read_text(encoding="utf-8")
    ]
    assert callers, "no test applies the anchor demand to this repository's own record"
    travelling = [path for path in callers if (probe.rolle(path) or ("", ""))[0] != "bestand"]
    assert travelling == [], f"the demand on this repository's anchor travels with the kit: {travelling}"
    rule = next(r for r in probe.regeln() if r["prefix"] == "tests/test_repo_settings.py")
    assert rule["rolle"] == "mechanismus", rule
    assert "RB-P4" in rule["reason"], rule["reason"]
    assert "the rest checks invented API answers" not in rule["reason"], rule["reason"]


def test_the_recorded_anchor_lies_in_this_history_and_leaves_a_window() -> None:
    """Require a nonempty window when the anchor is in this branch’s history."""
    record = adoption.commit_identity_anchor(REPO_ROOT)
    assert record.commit, record.reason
    size = adoption.anchor_window_size(REPO_ROOT, record.commit, record.day)
    if size is None:
        pytest.skip(f"the anchor {record.commit} is not an ancestor of HEAD")
    assert size > 0, "no commit follows the anchor, or none was authored on or after the recorded date"


def test_anchor_window_allows_an_existing_anchor_off_the_branch(tmp_path: Path, monkeypatch) -> None:
    """An older branch must skip the window check until it contains the anchor."""
    import subprocess
    from types import SimpleNamespace

    def git(*args: str) -> str:
        return subprocess.run(
            [
                "git",
                "-C",
                str(tmp_path),
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.com",
                "-c",
                "commit.gpgsign=false",
                "-c",
                "core.hooksPath=/dev/null",
                *args,
            ],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()

    git("init", "-q")
    git("commit", "--allow-empty", "-qm", "base")
    base = git("rev-parse", "HEAD")
    git("commit", "--allow-empty", "-qm", "anchor")
    anchor = git("rev-parse", "HEAD")
    git("checkout", "-q", "--detach", base)
    try:
        window = adoption.anchor_window_size
    except AttributeError:
        pytest.fail("the window check has no reader that answers 'not an ancestor' as a skip")
    day = date(2026, 1, 1)
    assert window(tmp_path, anchor, day) is None, "an anchor off the branch must skip, not fail"
    monkeypatch.setattr(sys.modules[__name__], "REPO_ROOT", tmp_path)
    record = SimpleNamespace(commit=anchor, reason="", day=day)
    monkeypatch.setattr(adoption, "commit_identity_anchor", lambda _root: record)
    with pytest.raises(pytest.skip.Exception, match="not an ancestor"):
        test_the_recorded_anchor_lies_in_this_history_and_leaves_a_window()
    # An anchor on the branch whose dated window is empty is a failure, not a skip.
    git("checkout", "-q", "--detach", anchor)
    git("commit", "--allow-empty", "-qm", "after the anchor")
    record.commit, record.day = anchor, date(9999, 1, 1)
    assert window(tmp_path, anchor, record.day) == 0
    with pytest.raises(AssertionError, match="no commit follows the anchor, or none was authored"):
        test_the_recorded_anchor_lies_in_this_history_and_leaves_a_window()
