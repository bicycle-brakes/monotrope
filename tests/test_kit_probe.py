"""How the kit probe launches its own pytest: serially, and with a known interpreter.

The targeted check runs the kit probe outside the verify admission; its process count is bounded
only because the probe starts pytest without an xdist worker option (bead coding-harness-bxxt.13).
The child suite is told its interpreter through `PYTHON` (bead coding-harness-f921). The probe's
subprocess is doubled here, so no second pytest session starts.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
KIT = REPO_ROOT / "scripts" / "kit"

sys.path.insert(0, str(KIT))
import probe  # noqa: E402


def test_probe_pytest_remains_serial(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Spec criterion 2. Planted fault: the probe command contains an xdist worker option."""
    launched: list[list[str]] = []

    def fake_run(command, *_args, **_kwargs):
        launched.append([str(part) for part in command])
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(probe.subprocess, "run", fake_run)
    assert probe._faelle(tmp_path) == {}, "no report was written, so no case is read"
    pytest_runs = [command for command in launched if command[1:3] == ["-m", "pytest"]]
    assert len(pytest_runs) == 1, launched
    (command,) = pytest_runs
    assert "-n" not in command, command
    assert not any(part.startswith("-n") and part != "-n" for part in command), command
    assert not any(part.startswith("--numprocesses") for part in command), command


def _child_environment(target: Path, monkeypatch: pytest.MonkeyPatch) -> dict[str, str]:
    """The environment the probe hands to its child suite, with a tracker render set by the caller."""
    handed_down: list[dict[str, str]] = []

    def fake_run(command, *_args, **kwargs):
        handed_down.append(dict(kwargs["env"]))
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setenv("BEAD_RENDER", "caller-render")
    monkeypatch.setattr(probe.subprocess, "run", fake_run)
    probe._faelle(target)
    (environment,) = handed_down
    return environment


@pytest.mark.parametrize("caller_value", [None, ""], ids=["absent", "empty"])
def test_probe_passes_its_interpreter_when_python_is_unset(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, caller_value: str | None
) -> None:
    """Criterion 2. Planted fault: the child receives no `PYTHON`, or an empty one."""
    if caller_value is None:
        monkeypatch.delenv("PYTHON", raising=False)
    else:
        monkeypatch.setenv("PYTHON", caller_value)

    environment = _child_environment(tmp_path, monkeypatch)

    assert environment.get("PYTHON") == sys.executable
    assert "BEAD_RENDER" not in environment, "the child suite must not see this repository's tracker"


@pytest.mark.parametrize(
    ("caller_value", "is_relative_path"),
    [
        ("python3", False),
        ("/opt/elsewhere/bin/python3", False),
        ("linked-venv/bin/python3", True),
        ("./linked-venv/bin/python3", True),
    ],
    ids=["bare-name", "absolute", "relative", "dot-relative"],
)
def test_probe_preserves_explicit_python(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, caller_value: str, is_relative_path: bool
) -> None:
    """Criterion 3. Planted fault: a changed value, a path left relative, or a resolved symlink."""
    interpreter = tmp_path / "linked-venv" / "bin" / "python3"
    interpreter.parent.mkdir(parents=True)
    interpreter.symlink_to(sys.executable)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PYTHON", caller_value)

    environment = _child_environment(tmp_path / "target", monkeypatch)

    # The caller stood in tmp_path; the expectation names that directory literally instead of reading the
    # process's cwd again, so a probe that joins to any other directory goes red (loop row L1-5).
    expected = str(tmp_path / caller_value) if is_relative_path else caller_value
    assert environment.get("PYTHON") == expected
    assert "BEAD_RENDER" not in environment, "the child suite must not see this repository's tracker"
