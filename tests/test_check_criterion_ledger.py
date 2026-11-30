"""The gate `criterion-ledger`: every test a plan names for a criterion still exists.

Criteria 1-23 of plans/changes/criterion-test-ledger/spec.md, and criteria
1-9 of plans/changes/ledger-adoption-date/spec.md: the archive-exemption
boundary is the adoption day the measured tree records for the gate in
`decisions/adoption.yaml` (ADR 0014). Every tree a test runs over is built
in `tmp_path` and carries a valid record unless its test plants an unusable
one; the only files of this repository read are the ones that travel with
the kit (`decisions/gates.yaml`, the kit manifest through `probe`, two phase
prompts, `docs/WORKFLOW.md`). Each test stands next to the fault that turns
it red.
"""

from __future__ import annotations

import inspect
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "check_criterion_ledger.py"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "kit"))
import check_criterion_ledger as gate  # noqa: E402
import probe  # noqa: E402

# --- helpers: every test builds its own tree -------------------------------


# The adoption day the tests record for a tree: the gate's exemption boundary
# (spec criteria 1 and 7 of ledger-adoption-date). A test that needs another
# day passes it to `_tree` or plants its own record over the default.
RECORDED_DAY = "2026-10-29"


def _record(root: Path, day: str = RECORDED_DAY) -> None:
    _put(root, "decisions/adoption.yaml", f"schema_version: 1\nadopted:\n  criterion-ledger: {day}\n")


def _tree(tmp_path: Path, day: str = RECORDED_DAY) -> Path:
    root = tmp_path / "repo"
    (root / "plans" / "changes").mkdir(parents=True, exist_ok=True)
    _record(root, day)
    return root


def _put(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _put_bytes(root: Path, rel: str, raw: bytes) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def _spec(count: int, body: str = "") -> str:
    numbers = "\n".join(f"{n}. Criterion {n} holds." for n in range(1, count + 1))
    return f"# Spec\n\n## Acceptance criteria\n\n{numbers}\n{body}"


def _ledger(*lines: str) -> str:
    return "## Criterion ledger\n\n" + "\n".join(lines) + "\n"


def _plan_text(ledger: str, date_line: str | None = "date: 2026-10-11") -> str:
    header = "---\ntitle: plan\n"
    if date_line is not None:
        header += f"{date_line}\n"
    return f"{header}---\n\n# Plan\n\n{ledger}"


def _test_file(*names: str) -> str:
    return "".join(f"def {name}() -> None:\n    pass\n\n" for name in names)


def _run(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


# --- criterion 1: live plans are held, whatever their date and class --------


def test_every_live_plan_is_held_whatever_its_date_and_class(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/old/spec.md", _spec(1))
    old = "---\ntitle: plan\ndate: 2026-09-01\nclass: bounded\n---\n\n# Plan\n"
    _put(root, "plans/changes/old/plan.md", old)
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "plans/changes/old/plan.md" in done.stdout


def test_a_live_change_without_a_plan_is_not_examined(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/only-research/research.md", "# Research\n")
    done = _run(root)
    assert done.returncode == 0, done.stdout
    assert "only-research" not in done.stdout
    assert "examined nothing" in done.stdout


# --- criterion 2: no ledger section, or more than one -----------------------


def test_a_plan_without_exactly_one_ledger_section_is_reported(tmp_path: Path) -> None:
    plain = "---\ntitle: plan\ndate: 2026-10-11\n---\n\n# Plan\n"
    for plan, marker in (
        (plain, 'no "## Criterion ledger" section'),
        (_plan_text(_ledger("- 1: not a test — review") + "\n" + _ledger("- 1: not a test — review")), "sections"),
        (
            plain.replace("# Plan\n", "# Plan\n\n```\n## Criterion ledger\n```\n"),
            'no "## Criterion ledger" section',
        ),
    ):
        root = _tree(tmp_path)
        _put(root, "plans/changes/x/spec.md", _spec(1))
        _put(root, "plans/changes/x/plan.md", plan)
        done = _run(root)
        assert done.returncode == 1, (marker, done.stdout)
        assert marker in done.stdout, done.stdout


# --- criteria 3 and 4: archived plans, held or exempt -----------------------


def test_an_archived_ledger_is_held_whatever_its_date(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/archive/old/spec.md", _spec(1))
    _put(
        root,
        "plans/changes/archive/old/plan.md",
        _plan_text(_ledger("- 1: tests/test_gone.py::test_deleted"), "date: 2026-10-01"),
    )
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "test_deleted" in done.stdout


def test_an_archived_plan_without_a_ledger_is_exempt_only_by_an_earlier_plain_date(tmp_path: Path) -> None:
    cases = [
        ("date: 2026-10-01", 0),
        ("date: 2026-10-28", 0),
        ("date: 2026-10-29", 1),
        ('date: "2026-10-01"', 1),
        ("date: 2026-10-01 # old", 1),
        ("created: 2026-10-01", 1),
        ("date: 2026-02-30", 1),
        ("date: 2026-10-01\ndate: 2026-10-02", 1),
    ]
    for date_line, expected in cases:
        root = _tree(tmp_path)
        _put(
            root,
            "plans/changes/archive/old/plan.md",
            f"---\ntitle: plan\n{date_line}\n---\n\n# Plan\n",
        )
        done = _run(root)
        assert done.returncode == expected, (date_line, done.stdout, done.returncode)
        if expected == 0:
            assert "1 archived plan dated before 2026-10-29 exempt" in done.stdout, date_line


def test_quoted_date_beside_plain_date_does_not_count(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/archive/old/plan.md", _plan_text("", 'date: 2026-10-01\ndate: "2026-10-02"'))
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        monkeypatch.setattr(gate, "_DATE", re.compile(r'date: "?([0-9]{4}-[0-9]{2}-[0-9]{2})"?'))
    output: list[str] = []
    assert gate.run(root, output.append) == 0, output
    assert "1 archived plan dated before 2026-10-29 exempt" in output[0]


def test_unusable_record_suppresses_live_plan_findings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/live/plan.md", _plan_text(""))
    (root / "decisions/adoption.yaml").unlink()
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        original = gate.measure

        def measure_with_premature_findings(path: Path):
            try:
                return original(path)
            except gate.CannotMeasure:
                findings: list[tuple[str, int, str]] = []
                gate._measure_plan(
                    path,
                    path / "plans/changes/live",
                    False,
                    gate.date.fromisoformat(RECORDED_DAY),
                    findings,
                    gate.Tally(),
                    {},
                )
                for plan, _, finding in findings:
                    print(f"{plan}: {finding}")
                raise

        monkeypatch.setattr(gate, "measure", measure_with_premature_findings)
    assert gate.run(root) == 3
    captured = capsys.readouterr()
    assert len(captured.out.splitlines()) == 1, captured.out
    assert "not measured" in captured.out and "decisions/adoption.yaml" in captured.out
    assert "criterion-ledger: YYYY-MM-DD" in captured.out
    assert "plans/changes/live/plan.md" not in captured.out
    assert captured.err == ""


def test_missing_changes_directory_precedes_missing_record(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = tmp_path / "repo"
    root.mkdir()
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        original = gate.measure

        def measure_record_first(path: Path):
            try:
                gate.adoption.adopted_on(path, gate.GATE)
            except gate.adoption.NotRecorded as error:
                raise gate.CannotMeasure(str(error)) from None
            return original(path)

        monkeypatch.setattr(gate, "measure", measure_record_first)
    output: list[str] = []
    assert gate.run(root, output.append) == 3
    assert len(output) == 1
    assert "has no plans/changes/ directory" in output[0], output
    assert "decisions/adoption.yaml" not in output[0]


# --- the adoption record is the boundary (criteria 1, 6, 7 of ledger-adoption-date)


def test_recorded_adoption_date_controls_exemption(tmp_path: Path) -> None:
    """Spec criterion 1 of ledger-adoption-date: the boundary is the day the
    tree records for the gate, never a constant, and the recorded day itself
    is held. Fault: the old constant 2026-10-11 stays the boundary — the
    2026-10-28 plan turns into a finding and the boundary does not move when
    the record changes."""
    for record_day, plan_day, expected in (
        ("2026-10-29", "2026-10-28", 0),
        ("2026-10-29", "2026-10-29", 1),
        ("2026-10-29", "2026-11-20", 1),
        ("2026-11-15", "2026-10-29", 0),
        ("2026-11-15", "2026-11-14", 0),
        ("2026-11-15", "2026-11-15", 1),
    ):
        root = _tree(tmp_path / f"record-{record_day}", record_day)
        _put(
            root,
            "plans/changes/archive/old/plan.md",
            f"---\ntitle: plan\ndate: {plan_day}\n---\n\n# Plan\n",
        )
        done = _run(root)
        assert done.returncode == expected, (record_day, plan_day, done.stdout, done.returncode)
        if expected == 0:
            assert f"1 archived plan dated before {record_day} exempt" in done.stdout, (record_day, plan_day)


def test_unusable_adoption_record_is_not_measured(tmp_path: Path) -> None:
    """Spec criterion 6 of ledger-adoption-date: a record the reader refuses
    stops the run before any plan is measured — exit 3, only the not-measured
    line with the record's remedy, no plan findings. Fault: an unusable record
    is accepted, or the remedy or exit differs, or the findings are listed
    anyway."""
    plan = "---\ntitle: plan\ndate: 2026-10-01\n---\n\n# Plan\n"
    cases = {
        "missing": None,
        "unreadable": b"\xff\xfe bad bytes",
        "malformed": b"adopted: [\n",
        "absent": b"schema_version: 1\nadopted:\n  interview-minimums: 2026-10-08\n",
        "quoted": b'schema_version: 1\nadopted:\n  criterion-ledger: "2026-10-29"\n',
        "impossible": b"schema_version: 1\nadopted:\n  criterion-ledger: 2026-02-30\n",
    }
    for case, raw in cases.items():
        root = _tree(tmp_path / case)
        _put(root, "plans/changes/archive/old/plan.md", plan)
        record = root / "decisions" / "adoption.yaml"
        if raw is None:
            record.unlink()
        else:
            record.write_bytes(raw)
        done = _run(root)
        assert done.returncode == 3, (case, done.stdout, done.returncode)
        assert "not measured" in done.stdout, (case, done.stdout)
        assert "decisions/adoption.yaml" in done.stdout, (case, done.stdout)
        assert "criterion-ledger: YYYY-MM-DD" in done.stdout, (case, done.stdout)
        assert "plans/changes/" not in done.stdout, (case, "a plan finding is listed anyway")
    # The root checks run first and keep their diagnostics; the record check
    # runs after them and before any plan is measured.
    done = _run(tmp_path / "no-such-root")
    assert done.returncode == 3
    assert "not measured" in done.stdout
    assert "is not a readable directory" in done.stdout, done.stdout
    assert "decisions/adoption.yaml" not in done.stdout, done.stdout
    root = _tree(tmp_path / "no-plans")
    (root / "decisions" / "adoption.yaml").unlink()
    done = _run(root)
    assert done.returncode == 3, (done.stdout, done.returncode)
    assert "not measured" in done.stdout


def test_summary_names_recorded_adoption_date(tmp_path: Path) -> None:
    """Spec criterion 7 of ledger-adoption-date: the exemption summary names
    the recorded adoption day. Fault: the summary names the old constant
    2026-10-11 or another date than the tree's record."""
    root = _tree(tmp_path, "2026-11-15")
    _put(root, "plans/changes/archive/old/plan.md", "---\ntitle: plan\ndate: 2026-11-14\n---\n\n# Plan\n")
    done = _run(root)
    assert done.returncode == 0, done.stdout
    assert "1 archived plan dated before 2026-11-15 exempt" in done.stdout, done.stdout
    assert "2026-10-11" not in done.stdout, "the summary names the old constant"


# --- criterion 5: the entry forms -------------------------------------------


def test_a_line_in_no_entry_form_is_reported_with_the_three_forms(tmp_path: Path) -> None:
    bad_lines = [
        "* 3: tests/test_a.py::test_b",
        "3: tests/test_a.py::test_b",
        "- 3: `tests/test_a.py::test_b`",
        "- 03: tests/test_a.py::test_b",
        "- 3: tests/test_a.py::TestA::test_b",
        "- 3: tests/test_a.py::test_b[case]",
        "- 3: tests/helpers.py::test_b",
        "- 3: tests/test_a.py::test_b - a hyphen for the dash",
        "- 3: not a test",
        "A sentence of prose instead of an entry.",
        "  - 3: tests/test_a.py::test_b",
    ]
    for line in bad_lines:
        root = _tree(tmp_path)
        _put(root, "plans/changes/x/spec.md", _spec(1))
        _put(root, "plans/changes/x/plan.md", _plan_text(_ledger(line)))
        done = _run(root)
        assert done.returncode == 1, (line, done.stdout)
        findings = [ln for ln in done.stdout.splitlines() if "none of the three entry forms" in ln]
        assert findings, (line, done.stdout)
        finding = findings[0]
        assert finding.startswith("plans/changes/x/plan.md:"), (line, finding)
        assert "- <n>: tests/<file>::<function>" in finding
        assert "not yet written tests/<file>::<function>" in finding
        assert "not a test — <what holds it>" in finding


def test_the_three_entry_forms_and_continuation_lines_are_read(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    ledger = _ledger(
        "- 1: tests/test_example.py::test_a",
        "- 2: tests/test_example.py::test_b — the fault that turns it red",
        "- 3: not yet written tests/test_example.py::test_c",
        "- 4: not a test — review holds this one",
        "- 4: not a test — a command holds this one",
        "- 5: not yet written tests/test_example.py::test_d",
        "  — the fault stands on the line below its entry",
    )
    _put(root, "plans/changes/x/spec.md", _spec(5))
    _put(root, "plans/changes/x/plan.md", _plan_text(ledger))
    _put(root, "tests/test_example.py", _test_file("test_a", "test_b"))
    done = _run(root)
    assert done.returncode == 0, (done.stdout, done.stderr)
    assert "held 1 plan (1 live, 0 archived)" in done.stdout
    assert "read 6 entries (2 test, 2 not yet written, 2 not a test)" in done.stdout


# --- criteria 6 and 7: a defined function, found by text --------------------


def test_the_gate_goes_red_when_a_named_test_is_deleted(tmp_path: Path) -> None:
    ledger = _ledger("- 1: tests/test_example.py::test_a")
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    _put(root, "plans/changes/x/plan.md", _plan_text(ledger))
    _put(root, "tests/test_example.py", _test_file("test_a"))
    assert _run(root).returncode == 0
    (root / "tests" / "test_example.py").unlink()
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "test_example.py" in done.stdout
    _put(root, "tests/test_example.py", _test_file("test_other"))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert '"test_a" is not defined in tests/test_example.py' in done.stdout


def test_a_prefix_or_an_indented_def_is_not_defined(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    _put(root, "plans/changes/x/plan.md", _plan_text(_ledger("- 1: tests/test_example.py::test_b")))
    body = (
        "def test_b_more() -> None:\n    pass\n\n\n"
        "class Wrapper:\n    def test_b(self) -> None:\n        pass\n\n\n"
        "def outer() -> None:\n    def test_b() -> None:\n        pass\n"
    )
    _put(root, "tests/test_example.py", body)
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert '"test_b" is not defined' in done.stdout


def test_the_gate_never_imports_a_named_test_file(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    _put(root, "plans/changes/x/plan.md", _plan_text(_ledger("- 1: tests/test_example.py::test_a")))
    module = (
        "from pathlib import Path\n"
        '(Path(__file__).resolve().parent / "imported_marker").write_text("imported", encoding="utf-8")\n\n\n'
        "def test_a() -> None:\n    pass\n"
    )
    _put(root, "tests/test_example.py", module)
    done = _run(root)
    assert done.returncode == 0, done.stdout
    assert not (root / "tests" / "imported_marker").exists()


# --- criteria 8 to 11: the not-yet-written and not-a-test kinds -------------


def test_a_live_not_yet_written_entry_is_accepted(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    promised = _plan_text(_ledger("- 1: not yet written tests/test_example.py::test_a"))
    _put(root, "plans/changes/x/plan.md", promised)
    done = _run(root)
    assert done.returncode == 0, done.stdout


def test_a_not_yet_written_entry_whose_test_exists_is_reported(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    promised = _plan_text(_ledger("- 1: not yet written tests/test_example.py::test_a"))
    _put(root, "plans/changes/x/plan.md", promised)
    _put(root, "tests/test_example.py", _test_file("test_a"))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "remove `not yet written`" in done.stdout


def test_an_archived_not_yet_written_entry_is_reported(tmp_path: Path) -> None:
    ledger = _ledger("- 1: not yet written tests/test_example.py::test_a")
    for test_file in (None, _test_file("test_a")):
        root = _tree(tmp_path)
        _put(root, "plans/changes/archive/x/spec.md", _spec(1))
        _put(root, "plans/changes/archive/x/plan.md", _plan_text(ledger, "date: 2026-10-01"))
        if test_file is not None:
            _put(root, "tests/test_example.py", test_file)
        done = _run(root)
        assert done.returncode == 1, done.stdout
        assert "not-yet-written entry" in done.stdout


def test_a_not_a_test_entry_is_accepted_on_its_form(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    ledger = _ledger(
        "- 1: not a test — the phase-6 review reads the help text against the spec",
        "- 2: not a test — tests/test_missing.py::test_gone would hold it, but nothing checks that",
    )
    _put(root, "plans/changes/x/spec.md", _spec(2))
    _put(root, "plans/changes/x/plan.md", _plan_text(ledger))
    done = _run(root)
    assert done.returncode == 0, done.stdout


# --- criteria 12 to 14: coverage, both ways ---------------------------------


def test_a_criterion_without_an_entry_is_reported(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(2))
    _put(root, "plans/changes/x/plan.md", _plan_text(_ledger("- 1: not a test — review holds it")))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "criterion 2 has no entry" in done.stdout


def test_an_entry_for_an_unknown_criterion_is_reported(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(16))
    ledger = _ledger(
        "- 1: tests/test_example.py::test_a",
        "- 99: tests/test_example.py::test_a",
    )
    _put(root, "plans/changes/x/plan.md", _plan_text(ledger))
    _put(root, "tests/test_example.py", _test_file("test_a"))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "criterion 99" in done.stdout


def test_a_plan_without_a_spec_or_its_criteria_is_reported(tmp_path: Path) -> None:
    ledger = _ledger("- 1: not a test — review holds it")
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/plan.md", _plan_text(ledger))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "spec.md" in done.stdout and "cannot be read" in done.stdout
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", "# Spec\n\nNothing numbered here.\n")
    _put(root, "plans/changes/x/plan.md", _plan_text(ledger))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "no criterion number" in done.stdout


def test_a_spec_without_numbers_gives_one_finding_not_one_per_entry(tmp_path: Path) -> None:
    """Review-loop row L2-2: a spec that yields no criterion number is one
    finding, not that finding plus an "entry names criterion N, which spec.md
    does not have" line per ledger entry. Fault: keeping the empty set in
    `numbers` in scripts/check_criterion_ledger.py after the "no criterion
    number" finding turns this red."""
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", "# Spec\n\nNothing numbered here.\n")
    ledger = _ledger(
        "- 1: tests/test_example.py::test_a",
        "- 2: tests/test_example.py::test_a",
        "- 3: not a test — review holds it",
    )
    _put(root, "plans/changes/x/plan.md", _plan_text(ledger))
    _put(root, "tests/test_example.py", _test_file("test_a"))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    lines = [line for line in done.stdout.splitlines() if line.strip()]
    assert len(lines) == 1, lines
    assert "no criterion number" in lines[0]


def test_criterion_numbers_are_read_across_level_3_headings_and_outside_fences(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    body = (
        "\n### A level-3 heading does not end the section\n\n"
        "2. Criterion two holds.\n\n"
        "```text\n9. A numbered line inside a fence is no criterion.\n```\n\n## Later\n"
    )
    _put(root, "plans/changes/x/spec.md", _spec(1, body))
    ledger = _ledger("- 1: not a test — review holds it", "- 2: not a test — review holds it")
    _put(root, "plans/changes/x/plan.md", _plan_text(ledger))
    done = _run(root)
    assert done.returncode == 0, done.stdout


# --- criteria 15 to 18: what a run says -------------------------------------


def test_a_clean_run_names_its_counts(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(3))
    ledger = _ledger(
        "- 1: tests/test_example.py::test_a",
        "- 2: tests/test_example.py::test_b — the fault",
        "- 3: not a test — review holds it",
    )
    _put(root, "plans/changes/x/plan.md", _plan_text(ledger))
    _put(root, "tests/test_example.py", _test_file("test_a", "test_b"))
    _put(root, "plans/changes/archive/old/plan.md", "---\ntitle: plan\ndate: 2026-10-10\n---\n\n# Plan\n")
    done = _run(root)
    assert done.returncode == 0, (done.stdout, done.stderr)
    assert "held 1 plan (1 live, 0 archived)" in done.stdout
    assert "read 3 entries (2 test, 0 not yet written, 1 not a test)" in done.stdout
    assert "1 archived plan dated before 2026-10-29 exempt" in done.stdout


def test_an_empty_tree_says_it_examined_nothing(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    done = _run(root)
    assert done.returncode == 0, done.stdout
    assert "examined nothing" in done.stdout
    assert "OK" not in done.stdout
    assert "pass" not in done.stdout
    assert "green" not in done.stdout


def test_each_finding_is_one_line_with_path_line_and_remedy(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    _put(root, "plans/changes/x/plan.md", _plan_text(_ledger("3: tests/test_a.py::test_b")))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    lines = done.stdout.splitlines()
    assert lines
    for line in lines:
        assert line.startswith("plans/changes/"), line
        assert " — " in line, line
    numbered = [line for line in lines if line.split(":")[1].isdigit()]
    assert numbered, lines
    summary = done.stderr.splitlines()
    assert any("findings in" in line for line in summary)


def test_an_unreadable_or_non_utf8_file_is_a_finding(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    _put_bytes(root, "plans/changes/x/plan.md", b"\xff\xfe bad bytes")
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "not valid UTF-8" in done.stdout
    assert "Traceback" not in done.stderr
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/plan.md", _plan_text(_ledger("- 1: not a test — review holds it")))
    _put_bytes(root, "plans/changes/x/spec.md", b"\xff\xfe bad bytes")
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "not valid UTF-8" in done.stdout
    assert "Traceback" not in done.stderr
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    _put(root, "plans/changes/x/plan.md", _plan_text(_ledger("- 1: tests/test_example.py::test_a")))
    (root / "tests" / "test_example.py").mkdir(parents=True)
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "cannot be read" in done.stdout
    assert "Traceback" not in done.stderr


def test_an_empty_plan_or_spec_is_reported_without_a_traceback(tmp_path: Path) -> None:
    """Review-loop row L1-1: `ord("")` raised on an empty file. Fault: test the
    byte-order mark with `ord(text[:1])` again and this run tracebacks."""
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    _put(root, "plans/changes/x/plan.md", "")
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert 'no "## Criterion ledger" section' in done.stdout
    assert "Traceback" not in done.stderr
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", "")
    _put(root, "plans/changes/x/plan.md", _plan_text(_ledger("- 1: not a test — review holds it")))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "Traceback" not in done.stderr


def test_a_doubled_ledger_heading_on_the_last_line_is_reported(tmp_path: Path) -> None:
    """Review-loop row L1-2: an empty second section raised IndexError. Fault:
    read the line as `sections[1][0][0]` again and this run tracebacks."""
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    plan = _plan_text(_ledger("- 1: not a test — review holds it")) + "\n## Criterion ledger"
    _put(root, "plans/changes/x/plan.md", plan)
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "sections — keep exactly one" in done.stdout
    last = len(plan.split("\n"))
    assert f"plans/changes/x/plan.md:{last}:" in done.stdout, done.stdout
    assert "Traceback" not in done.stderr


def test_a_not_yet_written_entry_whose_file_cannot_be_read_is_reported(tmp_path: Path) -> None:
    """Review-loop row L1-3: only a missing file may stand as not yet written.
    Fault: discard the read reason again and both runs go green."""
    promised = _plan_text(_ledger("- 1: not yet written tests/test_example.py::test_a"))
    for case, make in (
        ("directory", lambda root: (root / "tests" / "test_example.py").mkdir(parents=True)),
        ("bytes", lambda root: _put_bytes(root, "tests/test_example.py", b"\xff\xfe bad bytes")),
    ):
        root = _tree(tmp_path / case)
        _put(root, "plans/changes/x/spec.md", _spec(1))
        _put(root, "plans/changes/x/plan.md", promised)
        make(root)
        done = _run(root)
        assert done.returncode == 1, done.stdout
        assert "make the file readable UTF-8" in done.stdout


def test_the_summary_counts_a_change_with_plan_and_spec_findings_once(tmp_path: Path) -> None:
    """Review-loop row L1-5: findings on plan.md and spec.md of one change are
    one plan. Fault: count distinct finding paths and the summary says 2 plans."""
    root = _tree(tmp_path)
    _put_bytes(root, "plans/changes/x/spec.md", b"\xff\xfe bad bytes")
    _put(root, "plans/changes/x/plan.md", _plan_text(_ledger("- 1: tests/test_gone.py::test_a")))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert {"plans/changes/x/plan.md", "plans/changes/x/spec.md"} <= {
        line.split(":")[0] for line in done.stdout.splitlines()
    }, done.stdout
    assert "in 1 plan" in done.stderr, done.stderr


def test_a_root_it_cannot_measure_exits_3(tmp_path: Path) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()
    done = _run(empty)
    assert done.returncode == 3, (done.returncode, done.stdout)
    assert "not measured" in done.stdout
    done = _run(tmp_path / "missing")
    assert done.returncode == 3
    assert "not measured" in done.stdout
    a_file = tmp_path / "a_file"
    a_file.write_text("not a directory\n", encoding="utf-8")
    done = _run(a_file)
    assert done.returncode == 3
    assert "not measured" in done.stdout


def test_an_unlistable_plans_changes_directory_exits_3_without_a_traceback(tmp_path: Path) -> None:
    """Review-loop row L3-5: a plans/changes/ that exists but cannot be listed
    is a root that is not readable, so the run exits 3 with a clear message and
    no traceback. Fault: testing only is_dir() lets the PermissionError out of
    measure() (traceback, exit 1)."""
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        pytest.skip("root can list any directory")
    changes = tmp_path / "plans" / "changes"
    changes.mkdir(parents=True)
    changes.chmod(0o000)
    try:
        done = _run(tmp_path)
    finally:
        changes.chmod(0o755)
    assert done.returncode == 3, (done.returncode, done.stdout, done.stderr)
    assert "not measured" in done.stdout
    assert "Traceback" not in done.stderr, done.stderr


# --- criteria 19 to 23: the wiring and the texts ----------------------------


def test_gates_yaml_declares_criterion_ledger() -> None:
    doc = yaml.safe_load((REPO_ROOT / "decisions" / "gates.yaml").read_text(encoding="utf-8"))
    [entry] = [g for g in doc["gates"] if g["id"] == "criterion-ledger"]
    assert entry["command"] == "python3 scripts/check_criterion_ledger.py"
    shape = (entry["job"], entry["enforcement"], entry["floor"], entry["placement"])
    assert shape == ("verify", "block", False, "both")
    assert "Deleting 29 of 30" in entry["reason"]


def test_the_kit_carries_the_script_and_its_test() -> None:
    for path in ("scripts/check_criterion_ledger.py", "tests/test_check_criterion_ledger.py"):
        assert probe.rolle(path) is not None and probe.rolle(path)[0] == "mechanismus", path


def test_the_plan_prompt_requires_the_ledger() -> None:
    text = (REPO_ROOT / "prompts" / "03-plan.md").read_text(encoding="utf-8")
    assert "## The criterion ledger" in text
    assert "as entries of the criterion ledger below" in text
    assert "The gate `criterion-ledger` holds the ledger" in text
    for form in (
        "a test entry, `- <n>: tests/<path>::<function>`",
        "a not-yet-written entry, `- <n>: not yet written tests/<path>::<function>`",
        "a not-a-test entry, `- <n>: not a test — <what holds it>`",
    ):
        assert form in text, form
    block = text.split("## The criterion ledger", 1)[1].split("```markdown", 1)[1].split("```", 1)[0]
    examples = [line.strip() for line in block.splitlines() if line.strip().startswith("- ")]
    assert len(examples) == 3, examples
    for line in examples:
        assert gate.parse_entry(line) is not None, line


def test_the_implement_prompt_moves_the_ledger_with_the_tests() -> None:
    raw = (REPO_ROOT / "prompts" / "04-implement.md").read_text(encoding="utf-8")
    text = " ".join(raw.split())  # the prompt wraps its lines; the rules read on one line
    assert "The ledger moves with the tests." in text
    assert "removes `not yet written` from its line" in text
    assert "changes that ledger line in the same commit" in text


def test_the_workflow_names_the_gate_and_its_exemption() -> None:
    text = (REPO_ROOT / "docs" / "WORKFLOW.md").read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if line.startswith("| Criterion tests |")]
    assert len(rows) == 1, rows
    row = rows[0]
    assert "check_criterion_ledger.py" in row
    assert "criterion-ledger" in row
    assert "archived" in row
    # The boundary is the recorded adoption day (spec criterion 8 of
    # ledger-adoption-date): the row names the source and this repository's
    # current value, never the old constant.
    assert "decisions/adoption.yaml" in row
    assert "2026-10-29" in row
    assert "2026-10-11" not in row


def test_the_workflow_row_makes_moving_the_cutoff_a_governance_act() -> None:
    """Review-loop row L2-3: the cutoff comment in the gate points to
    docs/WORKFLOW.md for the rule that moving the date is a governance act, so
    the gate's row there must state it. Fault: deleting that sentence from the
    row turns this red."""
    text = (REPO_ROOT / "docs" / "WORKFLOW.md").read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if line.startswith("| Criterion tests |")]
    assert len(rows) == 1, rows
    assert "moving that cut-off date is a governance act" in rows[0]
    assert "decision pull request" in rows[0]


def test_the_gate_docstrings_name_the_recorded_adoption_date() -> None:
    """Spec criterion 9 of ledger-adoption-date: the gate's own prose — the
    module docstring and the `exempt_by_date` docstring of
    scripts/check_criterion_ledger.py — names the recorded adoption date from
    `decisions/adoption.yaml` as the archive-exemption boundary, not a fixed
    date. Fault: a docstring names the old constant 2026-10-11 (or any fixed
    date) as the boundary, drops the `criterion-ledger` entry of
    `decisions/adoption.yaml` as the source of the boundary, or cites
    `decisions.md` Q-2 as the source of the date."""
    for prose in (inspect.getdoc(gate), inspect.getdoc(gate.exempt_by_date)):
        assert prose is not None
        assert "decisions/adoption.yaml" in prose, prose
        assert "criterion-ledger" in prose, prose
        assert not re.search(r"\d{4}-\d{2}-\d{2}", prose), f"a fixed date stands in the prose: {prose!r}"
        assert "Q-2" not in prose, "decisions.md Q-2 is cited as the source of the date"


def test_a_backtick_fence_with_a_backtick_in_its_info_string_hides_no_criterion(tmp_path: Path) -> None:
    """Review-loop row F-4 (phase 6, Codex): a line such as "```note `example`"
    is no CommonMark opening fence (the info string of a backtick fence may not
    hold a backtick), so the criteria after it still count. A ledger naming
    only criterion 1 must report criterion 2 missing. Fault: treating the line
    as a fence hides criterion 2 and the run exits 0."""
    root = _tree(tmp_path)
    spec = "# Spec\n\n## Acceptance criteria\n\n1. First holds.\n```note `example`\n2. Second holds.\n"
    _put(root, "plans/changes/x/spec.md", spec)
    _put(root, "plans/changes/x/plan.md", _plan_text(_ledger("- 1: not a test — review holds it")))
    done = _run(root)
    assert done.returncode == 1, done.stdout
    assert "criterion 2 has no entry" in done.stdout, done.stdout


def test_an_unsearchable_change_directory_is_a_finding_and_later_plans_are_still_read(tmp_path: Path) -> None:
    """Review-loop row F-5 (phase 6, Codex): a live change directory without
    search permission makes the plan.md existence check raise PermissionError.
    The gate reports it as a finding for that plan (exit 1, no traceback) and
    still reads the plans after it. Fault: the unguarded exists() ends the run
    in a traceback before the later plan is examined."""
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        pytest.skip("root can search any directory")
    root = _tree(tmp_path)
    _put(root, "plans/changes/a-locked/plan.md", _plan_text(_ledger("- 1: not a test — review")))
    _put(root, "plans/changes/b-later/spec.md", _spec(2))
    _put(root, "plans/changes/b-later/plan.md", _plan_text(_ledger("- 1: not a test — review")))
    locked = root / "plans" / "changes" / "a-locked"
    locked.chmod(0o000)
    try:
        done = _run(root)
    finally:
        locked.chmod(0o755)
    assert done.returncode == 1, (done.returncode, done.stdout, done.stderr)
    assert "Traceback" not in done.stderr, done.stderr
    assert "plans/changes/a-locked/plan.md" in done.stdout, done.stdout
    assert "criterion 2 has no entry" in done.stdout, done.stdout


def test_a_not_yet_written_file_behind_an_unsearchable_directory_is_a_finding(tmp_path: Path) -> None:
    """Phase-6 row F-5, its second site: a `not yet written` entry whose test
    file lies behind a directory without search permission makes the existence
    check raise PermissionError. The gate reports the entry (exit 1, no
    traceback). Fault: a bare `path.exists()` in place of `_exists` ends the
    run in a traceback."""
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        pytest.skip("root can search any directory")
    root = _tree(tmp_path)
    _put(root, "plans/changes/x/spec.md", _spec(1))
    _put(
        root,
        "plans/changes/x/plan.md",
        _plan_text(_ledger("- 1: not yet written tests/locked/test_example.py::test_a")),
    )
    _put(root, "tests/locked/test_example.py", "def test_other():\n    pass\n")
    locked = root / "tests" / "locked"
    locked.chmod(0o000)
    try:
        done = _run(root)
    finally:
        locked.chmod(0o755)
    assert done.returncode == 1, (done.returncode, done.stdout, done.stderr)
    assert "Traceback" not in done.stderr, done.stderr
    assert "make the file readable UTF-8" in done.stdout, done.stdout


# ---------------------------------------------------------------------------
# The runner clears the marker of a test that exists (bead coding-harness-7g6h)
# ---------------------------------------------------------------------------


def test_clear_written_removes_the_marker_of_an_existing_test_only(tmp_path: Path) -> None:
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_done.py").write_text("def test_done():\n    pass\n", encoding="utf-8")
    plan = tmp_path / "plan.md"
    plan.write_text(
        "# Plan\n\n```text\n- 9: not yet written tests/test_done.py::test_done — an example\n```\n\n"
        "## Criterion ledger\n\n"
        "- 1: not yet written tests/test_done.py::test_done — written already\n"
        "- 2: not yet written tests/test_missing.py::test_missing — no file\n"
        "- 3: not yet written tests/test_done.py::test_other — no such function\n\n"
        "## Time used\n",
        encoding="utf-8",
    )
    assert gate.clear_written(tmp_path, plan) == [1]
    text = plan.read_text(encoding="utf-8")
    assert "- 1: tests/test_done.py::test_done — written already\n" in text
    assert "- 2: not yet written tests/test_missing.py::test_missing" in text
    assert "- 3: not yet written tests/test_done.py::test_other" in text
    assert "- 9: not yet written tests/test_done.py::test_done — an example" in text, "a fenced example changed"
    assert gate.clear_written(tmp_path, plan) == [], "a second pass changed the plan again"


def test_clear_written_leaves_a_fenced_example_inside_the_ledger_section(tmp_path: Path) -> None:
    # Pre-review row P239-1 (2026-10-25). Planted fault: a fence that stands under the ledger heading is
    # read as part of the section, and its example line is rewritten.
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_a.py").write_text("def test_a():\n    pass\n", encoding="utf-8")
    plan = tmp_path / "plan.md"
    plan.write_text(
        "# Plan\n\n## Criterion ledger\n\n```text\n- 1: not yet written tests/test_a.py::test_a — example\n```\n\n"
        "- 1: not yet written tests/test_a.py::test_a — real\n",
        encoding="utf-8",
    )
    assert gate.clear_written(tmp_path, plan) == [1]
    text = plan.read_text(encoding="utf-8")
    assert "- 1: not yet written tests/test_a.py::test_a — example" in text, "a fenced example changed"
    assert "- 1: tests/test_a.py::test_a — real" in text
