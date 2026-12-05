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
    """Review row L2-6, refuted by: an anchor at the tip, or one off this history, passes silently.

    The anchor must be an ancestor of the checked-out commit, and at least one commit must follow
    it, so the blocking check reads real commits and its window can never be empty by setting.
    """
    import subprocess

    record = adoption.commit_identity_anchor(REPO_ROOT)
    assert record.commit, record.reason
    git = ["git", "-c", "core.hooksPath=/dev/null", "-C", str(REPO_ROOT)]
    ancestor = subprocess.run([*git, "merge-base", "--is-ancestor", record.commit, "HEAD"], check=False)
    assert ancestor.returncode == 0, f"the anchor {record.commit} is not an ancestor of HEAD"
    count = subprocess.run(
        [*git, "rev-list", "--count", f"{record.commit}..HEAD"], capture_output=True, text=True, check=True
    )
    assert int(count.stdout.strip()) > 0, "no commit follows the anchor, so the check's window is empty"
