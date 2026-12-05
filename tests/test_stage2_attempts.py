"""The runner's attempt checkpoints carry their writer's name (spec commit-identity, criterion 13).

The case aims `stage2.checkpoint` at a real temporary repository and reads the commit
message back through the runner's own reader, so the trailer the change promises is the
trailer a checkpoint actually writes — omitting it, or naming another model than the one
whose edits the checkpoint holds, is red here. This file stays home with the runner
tests; it does not travel with the kit.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import stage2  # noqa: E402


@pytest.fixture
def _hermetic_git(monkeypatch: pytest.MonkeyPatch) -> None:
    """No outer git configuration reaches the temporary repository."""
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")


def _git(root: Path, *args: str) -> str:
    """One git call in the temporary repository, the commit identity carried explicitly."""
    done = subprocess.run(
        [
            "git",
            "-c",
            "user.name=stage2-runner",
            "-c",
            "user.email=stage2-runner@invalid",
            "-c",
            "commit.gpgsign=false",
            "-c",
            "maintenance.auto=false",
            "-c",
            "gc.auto=0",
            "-C",
            str(root),
            *args,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout.strip()


def _repo(tmp_path: Path) -> tuple[Path, str]:
    """A minimal repository: a provenance map that holds nothing, and one seed commit.

    No held document changes in this repository, so the checkpoint's stamp machinery
    measures nothing; its commitability guards run for real.
    """
    root = tmp_path / "runner"
    root.mkdir()
    _git(root, "init", "--quiet", "--initial-branch=main")
    (root / "provenance.yaml").write_text("paths: []\n", encoding="utf-8")
    (root / "notes.md").write_text("seed\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "chore: seed")
    return root, _git(root, "rev-parse", "HEAD")


def test_checkpoint_has_assistant_trailer(tmp_path: Path, _hermetic_git: None) -> None:
    """Criterion 13, refuted by: a checkpoint omits or misidentifies its writer.

    On a checkpoint that cannot carry the trailer at all, the call itself raises before
    anything runs, and the case fails with that reason stated.
    """
    root, baseline = _repo(tmp_path)
    (root / "plans").mkdir()
    (root / "plans" / "first.md").write_text("one\n", encoding="utf-8")
    try:
        stage2.checkpoint(
            root,
            "demo",
            baseline,
            message="feat(demo): implement accepted plan",
            attempt_label="implement-attempt-1",
            assistant="glm-5.3-flash",
        )
    except TypeError as error:
        pytest.fail(f"the checkpoint does not carry an assistant trailer: {error}")
    message = stage2._git_output(root, "log", "-1", "--format=%B")
    assert message.splitlines()[0] == "feat(demo): implement accepted plan"
    assert "Assisted-by: stage2 glm-5.3-flash" in message.splitlines()
    assert message.rstrip().endswith("Assisted-by: stage2 glm-5.3-flash")
    # A second model's checkpoint names its own writer, never the first model's (Q-1).
    (root / "plans" / "second.md").write_text("two\n", encoding="utf-8")
    stage2.checkpoint(
        root,
        "demo",
        _git(root, "rev-parse", "HEAD"),
        message="fix(demo): repair the taken rows",
        attempt_label="implement-attempt-2",
        assistant="gpt-6.1-terra",
    )
    message = stage2._git_output(root, "log", "-1", "--format=%B")
    assert "Assisted-by: stage2 gpt-6.1-terra" in message.splitlines()
    assert "Assisted-by: stage2 glm-5.3-flash" not in message.splitlines()


def _parsed_trailers(root: Path, message: str) -> list[str]:
    """The message's trailers as `git interpret-trailers --parse` reads them — the bead trailer's reader."""
    done = subprocess.run(
        ["git", "-C", str(root), "interpret-trailers", "--parse"],
        input=message,
        capture_output=True,
        text=True,
        check=True,
    )
    return [line for line in done.stdout.splitlines() if line]


def test_checkpoint_trailer_keeps_the_message_trailers_readable(tmp_path: Path, _hermetic_git: None) -> None:
    """Review row L1-3, refuted by: the assistant trailer hides the message's own trailers.

    A checkpoint message that already ends in a trailer block keeps that block whole: git's
    trailer reader parses only the last paragraph, so a trailer appended as a paragraph of its
    own would drop `Closes-Bead:` from every later read.
    """
    root, baseline = _repo(tmp_path)
    (root / "plans").mkdir()
    (root / "plans" / "closing.md").write_text("done\n", encoding="utf-8")
    stage2.checkpoint(
        root,
        "demo",
        baseline,
        message="feat(demo): finish the work\n\nCloses-Bead: coding-harness-demo",
        attempt_label="repair-attempt-1",
        assistant="gpt-6.1-terra",
    )
    message = stage2._git_output(root, "log", "-1", "--format=%B")
    trailers = _parsed_trailers(root, message)
    assert "Closes-Bead: coding-harness-demo" in trailers, (trailers, message)
    assert "Assisted-by: stage2 gpt-6.1-terra" in trailers, (trailers, message)


def test_checkpoint_names_every_model_whose_edits_it_holds(tmp_path: Path, _hermetic_git: None) -> None:
    """Review row L1-12, refuted by: a two-model checkpoint is committed under one model's name.

    A failed attempt's edits stay for the next attempt, which may be another model; the
    checkpoint then carries one `Assisted-by` trailer per model (spec criterion 13, Q-1),
    each once and in the order the models worked.
    """
    root, baseline = _repo(tmp_path)
    (root / "plans").mkdir()
    (root / "plans" / "shared.md").write_text("two writers\n", encoding="utf-8")
    stage2.checkpoint(
        root,
        "demo",
        baseline,
        message="feat(demo): implement accepted plan",
        attempt_label="implement-attempt-3",
        assistant=["glm-5.3-flash", "claude-sonnet-5-5", "glm-5.3-flash"],
    )
    message = stage2._git_output(root, "log", "-1", "--format=%B")
    trailers = [line for line in _parsed_trailers(root, message) if line.startswith("Assisted-by:")]
    assert trailers == ["Assisted-by: stage2 glm-5.3-flash", "Assisted-by: stage2 claude-sonnet-5-5"], message
