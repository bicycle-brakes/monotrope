"""The changed-line formalities gate: legacy lint never blocks, written lint always does."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_review_formalities as formalities  # noqa: E402

WRITTEN_DIFF = (
    "diff --git a/docs/new.md b/docs/new.md\n"
    "new file mode\n"
    "--- /dev/null\n"
    "+++ b/docs/new.md\n"
    "@@ -0,0 +1,3 @@\n"
    "+# Title\n"
    "+\n"
    "+A deliberately over-long line so markdownlint would report MD013 on it\n"
    "diff --git a/docs/old.md b/docs/old.md\n"
    "--- a/docs/old.md\n"
    "+++ b/docs/old.md\n"
    "@@ -8,0 +9 @@\n"
    "+one added line in a legacy file\n"
)

MIXED_DIFF = (
    "diff --git a/docs/mix.md b/docs/mix.md\n"
    "--- a/docs/mix.md\n"
    "+++ b/docs/mix.md\n"
    "@@ -4,2 +4,2 @@\n"
    "-old first\n"
    "-old second\n"
    "+new first\n"
    "+new second\n"
)

LINT_OUTPUT = "\n".join(
    [
        "docs/new.md:3:1 MD022 Headings should be surrounded by blank lines",
        "docs/old.md:10:1 MD012 Multiple consecutive blank lines [Expected: 1; Actual: 2]",
        "docs/untouched.md:2:1 MD022 Headings should be surrounded by blank lines",
    ]
)

SPEC_FIXTURE = '---\ntitle: "Spec — gate-fixture"\nclass: bounded\nappetite: 3\n---\n\n# Spec — gate-fixture\n'

PLAN_FIXTURE = (
    "---\n"
    'title: "Plan — gate-fixture"\n'
    "---\n"
    "\n"
    "```text\n"
    "For you:     hold the formalities.\n"
    "Done when:   the gate is green.\n"
    "Appetite:    3 h of phase 4.\n"
    "Not now:     semantic card-scope proof.\n"
    "Pre-mortem:  the card drifted from the spec.\n"
    "```\n"
    "\n"
    "## Time used\n"
    "\n"
    "2026-12-03 10:00:00–11:00:00 UTC, 3600 s — implement · attempt 1 · route codex · "
    "model gpt-6.1-terra · accepted · measured by the runner\n"
)


@pytest.fixture
def change_root(tmp_path: Path) -> Path:
    """A repository skeleton with the fixture change's plan and spec."""
    plans = tmp_path / "plans" / "changes" / "gate-fixture"
    plans.mkdir(parents=True)
    (plans / "plan.md").write_text(PLAN_FIXTURE, encoding="utf-8")
    (plans / "spec.md").write_text(SPEC_FIXTURE, encoding="utf-8")
    return tmp_path


def test_markdown_errors_only_on_written_lines_block() -> None:
    """An error on a line the change wrote blocks; the same defect on a legacy line never does."""
    written = formalities.written_lines(WRITTEN_DIFF)
    assert written["docs/new.md"] == {1, 2, 3}
    assert written["docs/old.md"] == {9}
    blocked = formalities.blocking_errors(LINT_OUTPUT, written)
    assert blocked == ["docs/new.md:3:1 MD022 Headings should be surrounded by blank lines"]
    # deletions do not consume new-file numbering: both replacements sit on new lines 4 and 5
    assert formalities.written_lines(MIXED_DIFF)["docs/mix.md"] == {4, 5}
    # an untouched file's findings are all legacy, whatever the line
    assert formalities.blocking_errors("docs/untouched.md:2:1 MD022 Headings", {}) == []


def test_card_and_time_ledger_are_mechanical() -> None:
    """The five-label card, the appetite equality and the runner-only time format hold or fail loudly."""
    assert formalities.card_appetite_problems(PLAN_FIXTURE, SPEC_FIXTURE) == []
    assert formalities.time_entry_problems(PLAN_FIXTURE) == []
    drifted = PLAN_FIXTURE.replace("Appetite:    3 h", "Appetite:    9 h")
    problems = formalities.card_appetite_problems(drifted, SPEC_FIXTURE)
    assert any("appetite" in item for item in problems)
    # a rewritten approved card without the five labels is a finding of the reused runner check
    broken = PLAN_FIXTURE.replace("Not now:     semantic card-scope proof.\n", "")
    assert any("plan card" in item for item in formalities.card_appetite_problems(broken, SPEC_FIXTURE))
    # an invented time entry (any line that is not a runner record) fails the gate
    invented = PLAN_FIXTURE.replace(
        "## Time used\n",
        "## Time used\n\nworked four hours on the gate, felt like more\n",
    )
    assert formalities.time_entry_problems(invented)
    assert formalities.time_entry_problems("no time section here") == []


def test_run_blocks_on_written_lint_only(change_root: Path) -> None:
    """The orchestrating run blocks only on written-line lint; a green fixture passes."""
    # the green lint output names only legacy lines: the MD013 on the written
    # line stays out, and the red case adds exactly that finding back
    legacy_only = "\n".join(LINT_OUTPUT.splitlines()[1:])
    assert formalities.run(change_root, "gate-fixture", None, diff_text=WRITTEN_DIFF, lint_output=legacy_only) == []
    red = formalities.run(
        change_root,
        "gate-fixture",
        None,
        diff_text=WRITTEN_DIFF,
        lint_output=legacy_only + "\ndocs/new.md:3:1 MD001 Heading levels",
    )
    assert any("docs/new.md:3:1" in item for item in red)
    # a missing tool fails the gate instead of passing it
    assert formalities.tool_failure_problems(127, "npx: command not found")
    assert formalities.tool_failure_problems(0, "") == []
    assert formalities.tool_failure_problems(1, "lint findings follow") == []


def test_the_linter_findings_on_standard_error_block(change_root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The real linter reports on standard error and without a column for a whole line.

    Planted fault: the gate reads standard output alone, or demands a column, and passes every error.
    """
    real_run = formalities.subprocess.run

    def fake_run(command: list[str], **options: object) -> object:
        if command[0] != "npx":
            return real_run(command, **options)
        finding = "docs/new.md:3 error MD012/no-multiple-blanks Multiple consecutive blank lines"
        return formalities.subprocess.CompletedProcess(command, 1, stdout="Summary: 1 issue", stderr=finding)

    monkeypatch.setattr(formalities.subprocess, "run", fake_run)
    problems = formalities.run(change_root, "gate-fixture", None, diff_text=WRITTEN_DIFF)
    assert [problem for problem in problems if "MD012" in problem], problems


def test_without_a_name_every_touched_change_is_checked(change_root: Path) -> None:
    """Planted fault: the gate needs a name and cannot run as a fixed command."""
    written = {"plans/changes/gate-fixture/plan.md": {1}, "plans/changes/absent/plan.md": {1}, "docs/new.md": {1}}
    assert formalities.touched_changes(change_root, written) == ["gate-fixture"]


def test_formality_gate_uses_same_merge_base_locally_and_in_ci() -> None:
    """Criterion 14: the formalities gate resolves one merge base for both callers, never two.

    Planted fault: a second, differing merge-base resolution (a local default of
    `HEAD~1`, or a hosted caller passing the PR head instead of the base commit)
    makes an untouched legacy line block locally or pass in CI.
    """
    source = (Path(__file__).resolve().parent.parent / "scripts" / "check_review_formalities.py").read_text(
        encoding="utf-8"
    )
    assert source.count('"git", "merge-base"') == 1, "a second merge-base resolution diverges hosted from local"
    assert formalities.resolve_base(None) == "origin/main"
    assert formalities.resolve_base("1234567") == "1234567"
    assert formalities.merge_base_command("origin/main") == ["git", "merge-base", "HEAD", "origin/main"]
    assert formalities.merge_base_command(formalities.resolve_base(None)) == formalities.merge_base_command(
        formalities.resolve_base("origin/main")
    )
    assert formalities.merge_base_command("1234567") == ["git", "merge-base", "HEAD", "1234567"]


GIT_IDENTITY = ("-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false")


def _git(root: Path, *args: str) -> str:
    """Real git in the fixture repository, without the caller's identity or signing."""
    done = subprocess.run(["git", *GIT_IDENTITY, *args], cwd=root, check=True, capture_output=True, text=True)
    return done.stdout.strip()


def test_the_gate_runs_on_a_real_repository(change_root: Path, monkeypatch: pytest.MonkeyPatch, capsys) -> None:
    """L4-5, criterion 14: `run` and `main`, with and without a name, with `--base`, on a real git repository.

    The fixture commits a legacy file with a lint error, then writes a new
    Markdown file the change has not added yet. The stand-in linter flags
    every first line that is not a heading. Planted fault: the gate reads
    `git diff` against the base alone, which leaves out a file not yet added,
    so a new file's error passes locally and blocks only in CI.
    """
    (change_root / "docs").mkdir()
    (change_root / "docs" / "old.md").write_text("legacy first line\n", encoding="utf-8")
    _git(change_root, "init", "--quiet")
    _git(change_root, "add", "-A")
    _git(change_root, "commit", "--quiet", "-m", "base")
    base = _git(change_root, "rev-parse", "HEAD")
    real_run = formalities.subprocess.run
    linted: list[list[str]] = []

    def fake_run(command: list[str], **options: object) -> object:
        if command[0] != "npx":
            return real_run(command, **options)
        linted.append(list(command[3:]))
        findings = [
            f"{path}:1 error MD041/first-line-heading First line in a file should be a top-level heading"
            for path in command[3:]
            if not (change_root / path).read_text(encoding="utf-8").startswith("#")
        ]
        return formalities.subprocess.CompletedProcess(
            command, 1 if findings else 0, stdout="", stderr="\n".join(findings)
        )

    monkeypatch.setattr(formalities.subprocess, "run", fake_run)
    assert formalities.run(change_root, None, base) == [], "an untouched legacy error blocked"
    (change_root / "docs" / "new.md").write_text("plain first line\n\nmore text\n", encoding="utf-8")
    problems = formalities.run(change_root, None, base)
    assert any(item.startswith("docs/new.md:1 ") for item in problems), "a new file's error passed locally"
    assert not any("docs/old.md" in item for item in problems)
    assert ["docs/new.md"] in linted
    capsys.readouterr()
    assert formalities.main(["--root", str(change_root), "--base", base]) == 1
    assert formalities.main(["--root", str(change_root), "--base", base, "--change", "gate-fixture"]) == 1
    assert "docs/new.md:1 " in capsys.readouterr().out
    # committed, the same error blocks exactly as the hosted caller sees it
    _git(change_root, "add", "-A")
    _git(change_root, "commit", "--quiet", "-m", "the change")
    assert formalities.main(["--root", str(change_root), "--base", base]) == 1
    (change_root / "docs" / "new.md").write_text("# A heading\n\nmore text\n", encoding="utf-8")
    assert formalities.main(["--root", str(change_root), "--base", base]) == 0
    # without a name, a touched change's plan is checked; a drifted card blocks
    plan = change_root / "plans" / "changes" / "gate-fixture" / "plan.md"
    plan.write_text(plan.read_text(encoding="utf-8").replace("Appetite:    3 h", "Appetite:    9 h"), encoding="utf-8")
    problems = formalities.run(change_root, None, base)
    assert any(item.startswith("gate-fixture: appetite") for item in problems), problems
    # a base that does not resolve fails the gate, it never passes it
    assert formalities.main(["--root", str(change_root), "--base", "no-such-base"]) == 1


def test_quoted_and_spaced_paths_and_unknown_lint_output_block() -> None:
    diff = '+++ "b/docs/\\303\\244 file.md"\n@@ -0,0 +1 @@\n+text\n'
    written = formalities.written_lines(diff)
    assert written == {"docs/ä file.md": {1}}
    finding = "docs/ä file.md:1:1 MD001 Heading levels"
    assert formalities.blocking_errors(finding, written) == [finding]
    assert formalities.blocking_errors("unrecognised diagnostic", written)


def test_card_appetite_uses_opening_card_and_shared_parser() -> None:
    plan = "# Plan\n\n```text\nFor you: x\nDone when: x\nAppetite: Two hours\nNot now: x\nPre-mortem: x\n```\n\n## Later\nAppetite: 99 hours\n"
    assert not formalities.card_appetite_problems(plan, "appetite: 2\n")
    assert not formalities.card_appetite_problems(plan.replace("Two hours", "3 hours 45 minutes"), "appetite: 3.75\n")


def test_missing_named_artifact_is_reported(change_root: Path) -> None:
    (change_root / "plans/changes/gate-fixture/spec.md").unlink()
    try:
        problems = formalities.run(change_root, "gate-fixture", None, diff_text="", lint_output="")
    except FileNotFoundError:
        pytest.fail("a missing spec must be reported, not raised")
    assert any("spec.md" in problem for problem in problems)


def test_lint_stderr_notices_do_not_block(change_root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_run(*args: object, **_kwargs: object) -> subprocess.CompletedProcess:
        return subprocess.CompletedProcess(args, 0, stdout="", stderr="npm WARN install notice\n")

    monkeypatch.setattr(formalities.subprocess, "run", fake_run)
    assert formalities.run(change_root, None, None, diff_text=WRITTEN_DIFF) == []


def test_markdown_excludes_change_plans_and_line_length() -> None:
    output = "\n".join(
        [
            "plans/changes/example/plan.md:1 MD001 headings",
            "docs/example.md:1 MD013 line length",
            "docs/example.md:2 MD001 headings",
        ]
    )
    written = {"plans/changes/example/plan.md": {1}, "docs/example.md": {1, 2}}
    assert formalities.blocking_errors(output, written) == ["docs/example.md:2 MD001 headings"]
