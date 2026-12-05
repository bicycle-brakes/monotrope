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
import adoption  # noqa: E402
import test_repo_settings  # noqa: E402


def test_this_repository_adopted_the_gate_on_2026_10_08() -> None:
    assert adoption.adopted_on(REPO_ROOT, "interview-minimums") == date(2026, 10, 8)


def test_this_repository_adopted_question_context_on_2026_10_15() -> None:
    assert adoption.adopted_on(REPO_ROOT, "question-context") == date(2026, 10, 15)


def test_this_repositorys_configured_anchor_resolves() -> None:
    """This repository's own demand on its configured anchor (criterion 14, S-18).

    The history check skips while no anchor stands, so it could vanish unnoticed;
    this case is the one that must not. Until the maintainer records the first
    anchor value in `decisions/adoption.yaml` (decisions.md, the last [DETAIL]),
    the demand is dormant: the case skips with the record's own reason.
    """
    record = adoption.commit_identity_anchor(REPO_ROOT)
    if record.commit is None:
        pytest.skip(f"{record.reason} — the first anchor value is the maintainer's to record")
    findings = test_repo_settings.ci_anchor_findings(REPO_ROOT)
    assert findings == [], "\n".join(findings)
