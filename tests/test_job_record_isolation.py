"""The suite's tests do not inherit the record of the detached job that runs them.

Each case runs a child pytest session under the real `tests/conftest.py` with `HARNESS_JOB_RECORD`
set to a sentinel, so it does not depend on whether the suite itself runs inside a job.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import jobs

TESTS_DIR = Path(__file__).resolve().parent

# A child plugin that notes the variable after each test, fixture teardowns included.
AFTER_EACH_TEST = """\
import os
from pathlib import Path

def pytest_runtest_logfinish(nodeid, location):
    with Path(os.environ["SEEN_AFTER"]).open("a", encoding="utf-8") as seen:
        seen.write(os.environ.get(RECORD_ENV, "<absent>") + "\\n")
"""
AFTER_EACH_TEST = f"RECORD_ENV = {jobs.RECORD_ENV!r}\n" + AFTER_EACH_TEST


def _run_child(tmp_path: Path, probe: str, tests: int) -> None:
    """Run `probe` in a child session; it must pass, and each test must leave the sentinel behind."""
    sentinel = str(tmp_path / "outer-job.json")
    seen = tmp_path / "seen-after"
    (tmp_path / "after_each_test.py").write_text(AFTER_EACH_TEST, encoding="utf-8")
    test_file = tmp_path / "test_probe.py"
    test_file.write_text(probe, encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "conftest", "-p", "after_each_test"]
        + ["-p", "no:cacheprovider", "-p", "no:xdist", "-rA", "-q", str(test_file)],
        cwd=tmp_path,
        env={key: value for key, value in os.environ.items() if key != "PYTEST_ADDOPTS"}
        | {
            "PYTHONPATH": os.pathsep.join([str(TESTS_DIR), str(tmp_path)]),
            jobs.RECORD_ENV: sentinel,
            "SEEN_AFTER": str(seen),
        },
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    output = result.stdout + result.stderr
    assert result.returncode == 0, output
    assert f"{tests} passed" in output, output
    assert seen.read_text(encoding="utf-8").splitlines() == [sentinel] * tests, output


def test_inherited_job_record_is_isolated(tmp_path: Path) -> None:
    probe = """\
import os
import pytest

@pytest.fixture
def own_fixture():
    assert RECORD_ENV not in os.environ
    yield
    assert RECORD_ENV not in os.environ

def test_absent(own_fixture):
    assert RECORD_ENV not in os.environ

def test_absent_after_undo(monkeypatch):
    monkeypatch.setenv(RECORD_ENV, "own")
    monkeypatch.undo()
    assert RECORD_ENV not in os.environ
"""
    _run_child(tmp_path, f"RECORD_ENV = {jobs.RECORD_ENV!r}\n" + probe, tests=2)


def test_explicit_job_record_is_available(tmp_path: Path) -> None:
    probe = """\
import os
import subprocess
import sys
import pytest

def invoked():
    code = f"import os; print(os.environ.get({RECORD_ENV!r}))"
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout.strip()

@pytest.fixture
def record_from_fixture(monkeypatch):
    monkeypatch.setenv(RECORD_ENV, "from-fixture")

def test_set_in_body(monkeypatch):
    monkeypatch.setenv(RECORD_ENV, "from-body")
    assert invoked() == "from-body"

def test_set_in_fixture(record_from_fixture):
    assert invoked() == "from-fixture"
"""
    _run_child(tmp_path, f"RECORD_ENV = {jobs.RECORD_ENV!r}\n" + probe, tests=2)
