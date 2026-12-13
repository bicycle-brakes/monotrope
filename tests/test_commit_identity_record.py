"""The commit-identity change's own record agrees with itself and with the code it shipped.

Review rows of the change's loop (L1-1, L1-6, L1-8, L1-17) found its documents contradicting
what stands: an open decision the change had already resolved, answers cited under question
ids that do not exist, the research skeleton's text beside the filled research, and a valve
comment calling a still-registered ramp closed. Each case below reads the files themselves.
The change folder is found under `plans/changes/` or, once archived, under
`plans/changes/archive/`. This file stays home (kit manifest: the `tests/` catch-all,
`bestand`).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import ramp_valves  # noqa: E402
import runner_sources  # noqa: E402

CHANGE = "commit-identity"


def _change_folder() -> Path:
    """The change's folder: active, or the one archived copy."""
    active = REPO_ROOT / "plans" / "changes" / CHANGE
    if active.is_dir():
        return active
    archived = sorted((REPO_ROOT / "plans" / "changes" / "archive").glob(f"*-{CHANGE}"))
    assert len(archived) == 1, f"the change folder of {CHANGE} is neither active nor archived once: {archived}"
    return archived[0]


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_commit_identity_spec_holds_no_open_decision() -> None:
    """L1-1, refuted by: the spec keeps an open `[DECISION]` and calls its criteria unfinished.

    The change is implemented against its criteria; a spec that still asks the question, or
    says the criteria cannot be final yet, contradicts the code it shipped.
    """
    spec = _read(_change_folder() / "spec.md")
    open_decisions = [line for line in spec.splitlines() if line.lstrip().startswith("[DECISION]")]
    assert open_decisions == [], open_decisions
    assert "must be answered before the criteria can be final" not in spec


def test_commit_identity_question_references_resolve() -> None:
    """L1-6, refuted by: a `decisions.md#Q-<n>` reference names a question decisions.md does not hold.

    Read in the spec and in the anchor's one reader (`scripts/adoption.py`), whose docstrings
    cite this change's answers.
    """
    folder = _change_folder()
    questions = set(re.findall(r"^## (Q-\d+)\b", _read(folder / "decisions.md"), re.MULTILINE))
    assert questions, "decisions.md holds no question heading to resolve a reference against"
    cited: dict[str, set[str]] = {}
    for path in (folder / "spec.md", REPO_ROOT / "scripts" / "adoption.py"):
        for question in re.findall(r"decisions\.md#(Q-\d+)", _read(path)):
            cited.setdefault(question, set()).add(path.name)
    dangling = {question: sorted(names) for question, names in cited.items() if question not in questions}
    assert dangling == {}, f"references to questions decisions.md does not hold: {dangling}"


def test_commit_identity_research_holds_no_skeleton_text() -> None:
    """L1-8, refuted by: the filled research keeps the skeleton's "empty" and provenance notes.

    The skeleton says the file is empty until phase 1 has run and that its frontmatter says
    `human-written`; both are false once the research stands.
    """
    research = " ".join(_read(_change_folder() / "research.md").split())
    assert "file is empty until it has run" not in research
    assert "that holds for this skeleton" not in research


def test_no_closing_comment_names_a_registered_valve() -> None:
    """L1-17, refuted by: a valve comment calls a ramp closed while the ramp stays registered.

    A closing comment (`# "<valve>" ... closed on <date>`) records a valve that left
    `REGEL_VENTILE`; naming one still registered says the ramp is closed and open at once.
    """
    source = _read(REPO_ROOT / "scripts" / "ramp_valves.py")
    closed = re.findall(r'^\s*# "([a-z0-9-]+)"[^\n]*\bclosed on\b', source, re.MULTILINE)
    contradicting = sorted(name for name in closed if name in ramp_valves.REGEL_VENTILE)
    assert contradicting == [], f"closing comments name registered valves: {contradicting}"


def test_commit_identity_plan_keeps_the_ramp_it_registers() -> None:
    """L1-17, refuted by: the plan removes the ramp the code keeps registered for the remainder.

    Spec criterion 11 keeps the commit-identity ramp for the unchecked remainder; while it
    stands in `REGEL_VENTILE`, no plan step may say it is removed.
    """
    plan = " ".join(_read(_change_folder() / "plan.md").split())
    if "commit-identity" in ramp_valves.REGEL_VENTILE:
        assert "remove only the commit-identity ramp" not in plan


def test_commit_identity_plan_reruns_the_full_check_before_phase_6() -> None:
    """L2-10, refuted by: the Definition of Done rests on a rejected attempt's record.

    The run's record ended on a rejected repair attempt, with no full `make verify` for the
    head under review. The plan names the step that supplies it — the full check on the final
    head, after the L1-20 fix and every later repair, before phase 6 — and the runner's phase-6
    entry runs that check itself before any reviewer starts.
    """
    plan = " ".join(_read(_change_folder() / "plan.md").split())
    steps = plan.split("## Steps and files", 1)[-1].split("## Criterion ledger", 1)[0]
    assert "Before phase 6, after the last repair" in steps, "the plan names no full check on the final head"
    assert "the full `make verify` runs on the final head" in steps
    assert "L1-20" in steps and "require_fresh_full_verification" in steps
    runner = runner_sources.runner_source()
    # The entry is found by its name and leading parameters: review-fewer-rounds added keyword-only
    # parameters to it, and this test asks what the entry does, not how it is called.
    review = runner.split("\ndef review(root: Path, change: str", 1)
    assert len(review) == 2, "the runner has no phase-6 entry `review`"
    body = review[1].split("\ndef ", 1)[0]
    assert "require_fresh_full_verification(" in body, "phase 6 starts a reviewer without the full check"


def test_commit_identity_full_check_entry_is_read_in_every_module(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """runner-modules criterion 13. Planted fault: `review` in a module of the map starts without the full check."""
    module = "def review(root: Path, change: str) -> None:\n    pass\n"
    monkeypatch.setattr(runner_sources, "ROOT", runner_sources.plant(tmp_path, "", module))
    with pytest.raises(AssertionError, match="without the full check"):
        test_commit_identity_plan_reruns_the_full_check_before_phase_6()
    runner_sources.plant(tmp_path, "", f"{module[:-9]}    module.require_fresh_full_verification(root, change)\n")
    test_commit_identity_plan_reruns_the_full_check_before_phase_6()
