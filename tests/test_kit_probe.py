"""How the kit probe launches its own pytest, and what it reports about an unexpected red case.

The targeted check runs the kit probe outside the verify admission; its process count is bounded
only because the probe starts pytest without an xdist worker option (bead coding-harness-bxxt.13).
The child suite is told its interpreter through `PYTHON` (bead coding-harness-f921). The failure
detail of an unexpected red case stands in the verdict (bead coding-harness-wy5q). The probe's
subprocess is doubled here, so no second pytest session starts; the exceptions are the test of the
file and line in a detail and the test of the whole run, which need the report a real pytest writes.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
KIT = REPO_ROOT / "scripts" / "kit"

sys.path.insert(0, str(KIT))
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import probe  # noqa: E402
from _verdict import Finding, Level, Verdict  # noqa: E402

HINT = "Add them with: python3 scripts/kit/probe.py --messen"
UNAVAILABLE = "no failure detail available"
DECLARED = "tests.test_ci::test_every_gate_step_has_a_mutation_test"


def _element(tag: str, text: str = "", message: str | None = None) -> str:
    """One `failure` or `error` element of a JUnit report."""
    attribute = "" if message is None else f" message={quoteattr(message)}"
    return f"<{tag}{attribute}>{escape(text)}</{tag}>"


def _cases(target: Path, monkeypatch: pytest.MonkeyPatch, entries: list[tuple[str, str]]) -> probe.Cases:
    """What the probe reads from a report with these (case name, child elements) entries, in this order."""
    body = ""
    for name, children in entries:
        classname, _, short = name.partition("::")
        body += f"<testcase classname={quoteattr(classname)} name={quoteattr(short)}>{children}</testcase>"

    def run(command, *_args, **_kwargs):
        (target / "junit.xml").write_text(f"<testsuites><testsuite>{body}</testsuite></testsuites>", encoding="utf-8")
        return subprocess.CompletedProcess(command, 0, "", "")

    with monkeypatch.context() as patch:
        patch.setattr(probe.subprocess, "run", run)
        return probe._faelle(target)


def _unexpected(verdict: Verdict) -> Finding:
    """The one finding that names the unexpected red cases."""
    (finding,) = [f for f in verdict.at(Level.BLOCK) if "red case(s) without a declared reason" in f.message]
    return finding


def test_unexpected_failures_show_their_own_junit_details(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Criterion 1. Planted fault: a detail is lost, assigned to another case, or names no file and line."""
    suite = tmp_path / "real" / "tests"
    suite.mkdir(parents=True)
    (suite.parent / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
    (suite / "test_bare.py").write_text(
        "def test_first():\n    assert 1 == 2\n\n\ndef test_second():\n    value = 1\n    assert value == 2\n",
        encoding="utf-8",
    )
    real = probe._faelle(suite.parent)
    first = "\n".join(real.details["tests.test_bare::test_first"])
    second = "\n".join(real.details["tests.test_bare::test_second"])
    assert "test_bare.py:2:" in first and "assert 1 == 2" in first, first
    assert "test_bare.py:7:" in second and "assert 1 == 2" in second, second

    cases = _cases(
        tmp_path,
        monkeypatch,
        [
            # A failed call and a failing teardown: pytest writes two entries under one name.
            ("tests.x::test_both", _element("failure", "the call broke")),
            ("tests.x::test_both", _element("error", "the teardown broke")),
            ("::tests.test_broken", _element("error", "ImportError: no module", "collection failure")),
            ("tests.x::test_message", _element("failure", "  \n ", "only the message")),
        ],
    )
    detail = _unexpected(probe.pruefe(faelle=cases)).detail
    names = f"::tests.test_broken\ntests.x::test_both\ntests.x::test_message\n\n{HINT}"
    assert detail.endswith("\n\n" + names), detail
    assert detail[: -len(names) - 2] == (
        "::tests.test_broken\n    ImportError: no module\n"
        "tests.x::test_both\n    the call broke\n    the teardown broke\n"
        "tests.x::test_message\n    only the message"
    )


def test_the_whole_run_prints_the_detail_and_ends_with_the_names(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Criteria 1 and 3 on the printed text. Planted fault: the texts are lost with the removed tree, or the print cuts."""
    target = tmp_path / "tree"

    def build(ziel: Path) -> None:
        (ziel / "tests").mkdir(parents=True)
        (ziel / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
        (ziel / "tests" / "test_bare.py").write_text(
            'def test_long():\n    raise AssertionError("START" + "m" * 3000 + "END")\n', encoding="utf-8"
        )

    monkeypatch.setattr(probe, "_baue", build)
    monkeypatch.setattr(probe.tempfile, "mkdtemp", lambda **_kwargs: str(target))
    monkeypatch.setattr(sys, "argv", ["probe.py"])
    assert probe.main() != 0
    assert not target.exists(), "the throwaway tree is removed before the verdict is printed"

    printed = capsys.readouterr().out
    block = printed.split("1 red case(s) without a declared reason\n", 1)[1].split("\n  - ", 1)[0].split("\n\n", 1)[0]
    name = "tests.test_bare::test_long"
    assert block.startswith(f"      {name}\n"), block
    assert "test_bare.py:2:" in block and "START" in block and "characters left out" in block, block
    assert block.rstrip().endswith("END") or "END\n" in block, block
    after = printed.split("END", 1)[1]
    assert f"      {name}\n" in after and HINT in after, after


def test_missing_failure_detail_is_reported(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Criterion 2. Planted fault: an empty failure stands without a note, or a plain case map fails."""
    cases = _cases(
        tmp_path,
        monkeypatch,
        [
            ("tests.x::test_blank", _element("failure", "  ", "  ")),
            ("tests.x::test_empty", "<failure/>"),
        ],
    )
    expected = f"tests.x::test_blank\n    {UNAVAILABLE}\ntests.x::test_empty\n    {UNAVAILABLE}\n\n"
    detail = _unexpected(probe.pruefe(faelle=cases)).detail
    assert detail.startswith(expected), detail


def test_plain_states_do_not_claim_an_empty_report(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Criterion 2, L3-1. Planted fault: a copied map loses the text and the note says the report held none."""
    cases = _cases(tmp_path, monkeypatch, [("tests.x::test_red", _element("failure", "E   assert 2 == 1"))])
    detail = _unexpected(probe.pruefe(faelle=dict(cases.cases))).detail
    note = f"{UNAVAILABLE} (the caller passed only pass and fail states)"
    assert detail.startswith(f"tests.x::test_red\n    {note}\n\n"), detail


def test_failure_detail_is_bounded_and_marked(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Criterion 3. Planted fault: no cut, a cut without the right count, or a cut over the joined elements."""
    exact = "e" * 2000
    long = "a" * 500 + "b" * 10 + "c" * 1500
    cases = _cases(
        tmp_path,
        monkeypatch,
        [
            ("tests.x::test_exact", _element("failure", exact)),
            ("tests.x::test_long", _element("failure", long)),
            ("tests.x::test_long", _element("error", "the teardown broke")),
            ("tests.x::test_message", _element("failure", "", long)),
        ],
    )
    cut = "a" * 500 + "\n… 10 characters left out …\n" + "c" * 1500
    assert cases.details["tests.x::test_exact"] == [exact]
    assert cases.details["tests.x::test_long"] == [cut, "the teardown broke"]
    assert cases.details["tests.x::test_message"] == [cut]
    detail = _unexpected(probe.pruefe(faelle=cases)).detail
    assert detail.count("… 10 characters left out …") == 2
    assert "b" * 10 not in detail


def test_declared_failure_detail_is_not_printed(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Criterion 4. Planted fault: the text of a declared red case reaches the verdict or `--messen`."""
    assert DECLARED in probe.REIST_NICHT
    cases = _cases(
        tmp_path,
        monkeypatch,
        [
            (DECLARED, _element("failure", "SECRET-OF-A-DECLARED-RED")),
            ("tests.x::test_unexpected", _element("failure", "the unexpected text")),
        ],
    )
    rendered = probe.pruefe(faelle=cases).render()
    assert "the unexpected text" in rendered
    assert "SECRET-OF-A-DECLARED-RED" not in rendered

    monkeypatch.setattr(probe, "fahre", lambda: cases)
    monkeypatch.setattr(sys, "argv", ["probe.py", "--messen"])
    assert probe.main() == 0
    assert "SECRET-OF-A-DECLARED-RED" not in capsys.readouterr().out


def test_failure_details_do_not_change_probe_decisions(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Criterion 5. Planted fault: a detail changes a block, a count or the exit code, or a 26th case is shown."""
    names = [f"tests.x::test_{i:02}" for i in range(26)]
    entries = [(name, _element("failure", f"detail of {name}")) for name in names]
    cases = _cases(tmp_path, monkeypatch, entries)
    with_details = probe.pruefe(faelle=cases)
    without = probe.pruefe(faelle=dict(cases.cases))

    assert with_details.exit_code() == without.exit_code() != 0
    assert [(f.level, f.message) for f in with_details.findings] == [(f.level, f.message) for f in without.findings]
    unexpected = _unexpected(with_details)
    assert unexpected.message == "26 red case(s) without a declared reason"
    assert unexpected.detail.endswith("\n\n" + "\n".join(names[:25]) + f"\n  …\n\n{HINT}")
    assert f"detail of {names[24]}" in unexpected.detail
    assert names[25] not in unexpected.detail
    others = [f.detail for f in with_details.findings if f.message != unexpected.message]
    assert others == [f.detail for f in without.findings if f.message != unexpected.message]

    enforcer = _cases(tmp_path, monkeypatch, [(probe.BESITZER_FALL, _element("failure", "the owner is missing"))])
    holding = [f for f in probe.pruefe(faelle=enforcer).findings if "the owner is missing" in f.detail]
    assert [f.message for f in holding] == ["1 red case(s) without a declared reason"]


def test_measurement_output_omits_failure_details(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Criterion 6. Planted fault: `--messen` prints a detail or another reason."""
    cases = _cases(
        tmp_path,
        monkeypatch,
        [
            (DECLARED, _element("failure", "the declared text")),
            ("tests.x::test_red", _element("failure", "the text")),
            ("tests.x::test_green", ""),
        ],
    )
    monkeypatch.setattr(probe, "fahre", lambda: cases)
    monkeypatch.setattr(sys, "argv", ["probe.py", "--messen"])
    assert probe.main() == 0
    assert capsys.readouterr().out == (
        "# 2 red of 3; set the reasons by hand\n"
        "REIST_NICHT: dict[str, str] = {\n"
        f'    "{DECLARED}": "bestand-dieses-repos",\n'
        '    "tests.x::test_red": "bestand-dieses-repos",\n'
        "}\n"
    )


def _reported(
    target: Path,
    monkeypatch: pytest.MonkeyPatch,
    report: bytes | None,
    code: int = 1,
    stdout: str = "",
    stderr: str = "",
) -> probe.Cases:
    """What the probe reads when pytest ends with this code and output and leaves these report bytes, or none."""
    target.mkdir(parents=True, exist_ok=True)

    def run(command, *_args, **_kwargs):
        if report is not None:
            (target / "junit.xml").write_bytes(report)
        return subprocess.CompletedProcess(command, code, stdout, stderr)

    with monkeypatch.context() as patch:
        patch.setattr(probe.subprocess, "run", run)
        return probe._faelle(target)


def _report_finding(cases: probe.Cases, state: str) -> Finding:
    """The one blocking finding about the report; the empty-case finding must not stand beside it."""
    verdict = probe.pruefe(faelle=cases)
    blocks = verdict.at(Level.BLOCK)
    assert verdict.exit_code() != 0
    assert not [f for f in blocks if "not a single test case" in f.message]
    (finding,) = [f for f in blocks if "pytest report" in f.message]
    assert finding.message == f"the probe's pytest report is {state}"
    return finding


def test_missing_report_blocks_with_diagnostic(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Spec criterion 1. Planted fault: a missing report passes, reads as an empty case set or raises."""
    finding = _report_finding(_reported(tmp_path, monkeypatch, None), "missing")
    assert "report: junit.xml is missing" in finding.detail.splitlines()[-5:]


@pytest.mark.parametrize(
    ("report", "error_text"),
    [(b"", "no element found"), (b"<testsuites><testsu", "unclosed token"), (b"<testsuites/>", "Permission denied")],
    ids=["empty", "cut", "denied"],
)
def test_unreadable_report_blocks_with_diagnostic(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, report: bytes, error_text: str
) -> None:
    """Spec criterion 2. Planted fault: an unreadable report passes, hides the error text or raises."""
    if error_text == "Permission denied":

        def denied(source, *_args, **_kwargs):
            raise PermissionError(13, "Permission denied", str(source))

        monkeypatch.setattr(probe.ET, "parse", denied)
    finding = _report_finding(_reported(tmp_path, monkeypatch, report), "unreadable")
    ending = finding.detail.splitlines()[-5:]
    assert "report: junit.xml is unreadable" in ending
    assert [line for line in ending if line.startswith("read error: ") and error_text in line], ending


@pytest.mark.parametrize(
    ("code", "expected"),
    [(3, "pytest exit code: 3"), (-9, "pytest exit code: -9 (signal 9)"), (-15, "pytest exit code: -15 (signal 15)")],
    ids=["plain", "killed", "terminated"],
)
@pytest.mark.parametrize(("report", "state"), [(None, "missing"), (b"", "unreadable")], ids=["missing", "unreadable"])
def test_report_failure_identifies_exit_and_signal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, report: bytes | None, state: str, code: int, expected: str
) -> None:
    """Spec criterion 3. Planted fault: the code is left out or converted, or the signal is not named."""
    noise = "line\n" * 20
    cases = _reported(tmp_path, monkeypatch, report, code=code, stdout=noise, stderr=noise)
    ending = _report_finding(cases, state).detail.splitlines()[-5:]
    assert expected in ending, ending
    assert f"report: junit.xml is {state}" in ending, ending


def test_report_failure_bounds_both_output_tails(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Spec criterion 4. Planted fault: a wrong or unmarked tail, a filtered one, or a decode that raises."""

    def streams(detail: str) -> tuple[str, str]:
        after = detail.split("pytest standard output:\n", 1)[1]
        out, after = after.split("\npytest standard error:\n", 1)
        return out, after.rsplit("\nreport: ", 1)[0]

    long = "x" * 10 + "a" * 1500
    exact = DECLARED + "b" * (1500 - len(DECLARED))
    cut = "… 10 characters left out …\n" + "a" * 1500
    for out, err, expected in [
        (long, exact, (cut, exact)),
        (exact, long, (exact, cut)),
        ("", "", ("(empty)", "(empty)")),
    ]:
        cases = _reported(tmp_path, monkeypatch, None, stdout=out, stderr=err)
        assert streams(_report_finding(cases, "missing").detail) == expected

    real_run = subprocess.run

    def undecodable(_command, *_args, **kwargs):
        child = "import os; os.write(1, b'before\\xffafter'); os.write(2, b'left\\xferight')"
        return real_run([sys.executable, "-c", child], **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(probe.subprocess, "run", undecodable)
        cases = probe._faelle(tmp_path)
    assert streams(_report_finding(cases, "missing").detail) == ("before�after", "left�right")


@pytest.mark.parametrize(("report", "state"), [(None, "missing"), (b"<a", "unreadable")], ids=["missing", "unreadable"])
def test_measurement_reports_unreadable_or_missing_report(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    report: bytes | None,
    state: str,
) -> None:
    """Spec criterion 5. Planted fault: `--messen` exits zero, prints a list or says something else."""
    cases = _reported(tmp_path, monkeypatch, report, stdout="out text", stderr="error text")
    finding = _report_finding(cases, state)
    monkeypatch.setattr(probe, "fahre", lambda: cases)
    monkeypatch.setattr(sys, "argv", ["probe.py", "--messen"])
    assert probe.main() != 0
    printed = capsys.readouterr()
    assert printed.out == ""
    assert printed.err == f"{finding.message}\n{finding.detail}\n"


@pytest.mark.parametrize("report", [b"<testsuites/>", b"<other><child/></other>"], ids=["suites", "other-root"])
def test_readable_empty_report_keeps_empty_case_finding(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, report: bytes
) -> None:
    """Spec criterion 6. Planted fault: a readable empty report is taken for a report failure."""
    blocks = probe.pruefe(faelle=_reported(tmp_path, monkeypatch, report)).at(Level.BLOCK)
    empty = [f for f in blocks if "not a single test case" in f.message]
    assert [(f.message, f.detail) for f in empty] == [
        ("the probe collected not a single test case; then it measures nothing (RB-G7)", "")
    ]
    assert not [f for f in blocks if "pytest report" in f.message]


def test_readable_report_ignores_pytest_exit_for_verdict(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Spec criterion 7. Planted fault: a non-zero exit code alone changes the verdict."""
    report = (
        b'<testsuites><testsuite><testcase classname="tests.x" name="test_green"/>'
        b'<testcase classname="tests.x" name="test_red"><failure>broke</failure></testcase></testsuite></testsuites>'
    )
    clean, failed = (
        probe.pruefe(faelle=_reported(tmp_path / str(code), monkeypatch, report, code=code)) for code in (0, 1)
    )
    assert clean.findings == failed.findings
    assert not [f for f in failed.findings if "pytest report" in f.message]


def test_probe_pytest_remains_serial(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Spec criterion 2. Planted fault: the probe command contains an xdist worker option."""
    launched: list[list[str]] = []

    def fake_run(command, *_args, **_kwargs):
        launched.append([str(part) for part in command])
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(probe.subprocess, "run", fake_run)
    assert probe._faelle(tmp_path).cases == {}, "no report was written, so no case is read"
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


def test_report_failure_survives_copy_of_case_map(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    original = _reported(tmp_path, monkeypatch, None)
    assert hasattr(original, "cases"), "report failure must travel beside the case map"
    copied = probe.Cases({**original.cases})
    copied.report_failure = original.report_failure
    assert copied.report_failure == original.report_failure and copied.report_failure is not None
    assert copied != probe.Cases({})


def test_copied_case_map_keeps_report_failure_in_verdict(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import copy

    original = _reported(tmp_path, monkeypatch, None)
    assert hasattr(original, "cases"), "report failure must travel beside the case map"
    copied = copy.copy(original)
    copied.cases = {**original.cases}
    _report_finding(copied, "missing")


def test_report_failure_preserves_child_newlines(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    real_run = subprocess.run

    def child(_command, *_args, **kwargs):
        return real_run(
            [sys.executable, "-c", "import os; os.write(1, b'a\\rb\\r\\nc\\xff'); os.write(2, b'x\\ry\\r\\nz')"],
            **kwargs,
        )

    with monkeypatch.context() as patch:
        patch.setattr(probe.subprocess, "run", child)
        cases = probe._faelle(tmp_path)
    detail = _report_finding(cases, "missing").detail
    assert "pytest standard output:\na\\rb\\r\nc�\npytest standard error:\nx\\ry\\r\nz\nreport:" in detail


@pytest.mark.parametrize("stream", ["stdout", "stderr"])
def test_report_failure_escapes_line_boundaries_in_both_modes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], stream: str
) -> None:
    raw = "a\rb\r\nc\vd\fe\x1cf\x1dg\x1eh\x85i\u2028j\u2029k"
    visible = r"a\rb\r" + "\n" + r"c\vd\fe\x1cf\x1dg\x1eh\x85i\u2028j\u2029k"
    cases = _reported(tmp_path, monkeypatch, None, **{stream: raw})
    label = "pytest standard output" if stream == "stdout" else "pytest standard error"
    monkeypatch.setattr(probe, "fahre", lambda: cases)
    monkeypatch.setattr(sys, "argv", ["probe.py"])
    assert probe.main() != 0
    normal = capsys.readouterr()
    assert f"{label}:\n      " + visible.replace("\n", "\n      ") in normal.out
    assert normal.err == ""
    monkeypatch.setattr(sys, "argv", ["probe.py", "--messen"])
    assert probe.main() != 0
    measured = capsys.readouterr()
    assert f"{label}:\n{visible}" in measured.err
    assert measured.out == ""
