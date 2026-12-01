"""The starting-tree check before draft, implement and model-backed repair (bead coding-harness-yv9i.3).

Before any runner write or model call, the cheap locally runnable document gates run to completion
once on the entry tree: a fault the verb cannot fix refuses the invocation, a fixable one is
reported on standard error and into the attempt's prompt, and a green tree starts the ordinary
route. Every case here runs the runner in-process against a temporary repository and stand-ins, as
`test_stage2.py` does; no test starts a real model, a real ruff, a real pytest or a network call.
The gate answers are written in the real gates' own output dialects, keyed by each gate's declared
command, so the runner's path readers are exercised against what the gates really print.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import ci_gates  # noqa: E402
import stage2  # noqa: E402
from test_stage2 import (  # noqa: E402
    PLAN_CARD,
    LocalCommands,
    World,
    assert_no_dispatch,
    codex_ok,
    draft_world,
    gate_red_then_green,
    git,
    passing_draft,
    prompt_of,
    repair_world,
    seed_tests,
    successful_implementation,
)
from test_stage2 import world as stage2_world  # noqa: E402

world = stage2_world

FIX_STAMP = "python3 scripts/check_frontmatter_current.py --stamp"
ADR_MISSING = (
    "adr-answers: demo: no answer — plans/changes/demo/spec.md is a feature and "
    "decisions/answers/demo/adr.yaml does not exist; "
    "fix: python3 scripts/harness.py decide adr --change demo --adr 0007-existing-record\n"
)
LEDGER_FAULT = "plans/changes/demo/plan.md:14: the ledger names tests/test_missing.py, which no test reaches\n"
REGISTRY_FAULT = "  - plans/changes/demo/plan.md: no readable frontmatter\n"
REPORT_ONLY_FAULT = "docs/README.md: a broken link to plans/INDEX.md\n"
UNATTRIBUTABLE = "gate red\n"

SPEC_AND_PLAN = {
    "plans/changes/demo/spec.md": "---\ntitle: Spec\nupdated: 2026-09-30\nbead: demo-1\n---\n\n# Spec\n",
    "plans/changes/demo/plan.md": PLAN_CARD,
}

# The entry cases: (verb, gate-command needle, the failing path the case expects, out-of-scope flag).
# An empty path is the unattributable case, and the ADR case is the one whose refusal names the
# answer file the maintainer alone may write.
OUTSIDE_CASES = [
    ("draft", "check_frontmatter_current.py", "plans/changes/demo/decisions.md", False),
    ("implement", "check_frontmatter_current.py", "plans/changes/demo/decisions.md", False),
    ("repair", "check_frontmatter_current.py", "plans/changes/demo/decisions.md", False),
    ("implement", "check_frontmatter_current.py", "plans/changes/demo/research.md", False),
    ("repair", "check_frontmatter_current.py", "plans/changes/demo/research.md", False),
    ("implement", "check_adr_answers.py", "decisions/answers/demo/adr.yaml", True),
    ("repair", "check_adr_answers.py", "decisions/answers/demo/adr.yaml", True),
]
FIXABLE_CASES = [
    ("implement", "check_frontmatter_current.py", "plans/changes/demo/plan.md", False),
    ("draft", "check_frontmatter_current.py", "plans/changes/demo/research.md", False),
    ("draft", "check_criterion_ledger.py", "plans/changes/demo/plan.md", False),
    ("implement", "check_interview_minimums.py", "", True),
]


def stale_output(path: str) -> str:
    """A stale-date finding as `check_frontmatter_current.py` prints it, with its fix command."""
    return f"{path}: STALE — updated 2026-09-29 predates the work\nfix: {FIX_STAMP}\n"


def entry_output(needle: str, path: str, adr: bool) -> str:
    """The red output the case's gate answers with: the real dialect of that gate."""
    if adr:
        return ADR_MISSING
    if needle == "check_criterion_ledger.py":
        return LEDGER_FAULT
    if needle == "check_interview_minimums.py":
        return UNATTRIBUTABLE
    return stale_output(path)


def entry_red(commands: LocalCommands, needle: str, output: str) -> None:
    """The named entry gate answers red with `output`; every other entry gate answers green."""

    def outcome(command: list[str]) -> tuple[int, str]:
        return (1, output) if needle in command[2] else (0, "")

    commands.outcomes["entry"] = outcome


def prepared(world: World, verb: str) -> None:
    """The standing scenario a verb starts from: a draft, an implement and a repair each can run."""
    if verb == "draft":
        draft_world(world)
        passing_draft(world)
    elif verb == "implement":
        successful_implementation(world)
    else:
        repair_world(world)


def model_of(verb: str) -> str:
    """The stand-in program a verb's model call starts: Codex for the draft and the repair."""
    return "codex" if verb in ("draft", "repair") else "claude"


def hand_record(world: World) -> None:
    """A decided loop record whose one taken row names a runner-held path: a hand-only repair."""
    world.write_record([("L1-1", "taken — test_a", "no")])
    text = world.record().read_text(encoding="utf-8").replace("| src/app.py:1 |", "| docs/journal/ |")
    world.record().write_text(text, encoding="utf-8")


def test_entry_selection_and_retry_boundary(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Criterion 1. Planted fault: a gate after a red entry gate is skipped, a retry repeats the
    starting-tree check, or a second `preflight:` line names it."""
    selection = stage2.entry_gate_selection()
    assert selection, "the registry's own gates selected nothing"
    assert selection == [gate for gate in stage2.document_gates() if ci_gates.declared_cheap(gate)]
    assert all(not gate["admission"] for gate in selection), "a gate needing admission was selected"
    assert {gate["enforcement"] for gate in selection} <= {"block", "report"}

    draft_world(world)
    world.script(
        codex=[
            codex_ok("T1", "drafted", plant=SPEC_AND_PLAN),
            codex_ok("T1", "again", plant=SPEC_AND_PLAN),
        ]
    )
    commands = LocalCommands(monkeypatch)
    entry_red(commands, "plans_registry.py", REGISTRY_FAULT)
    gate_red_then_green(commands, UNATTRIBUTABLE, reds=1)
    assert world.run("draft") == 0
    error = capsys.readouterr().err
    assert error.count(stage2.PREFLIGHT_LABEL) == 1, error
    assert "result: fixable faults reported" in error, error
    ran = [record["command"][2] for record in commands.of("entry")]
    assert len(ran) == len(selection), "a gate after the red entry gate was skipped"
    assert any("check_criterion_ledger.py" in shell for shell in ran), ran
    assert len(world.calls("codex")) == 2, "the retry after the red post-run check did not start"


@pytest.mark.parametrize("verb, needle, path, adr", OUTSIDE_CASES)
def test_outside_scope_stops_all_verbs(
    world: World,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    verb: str,
    needle: str,
    path: str,
    adr: bool,
) -> None:
    """Criterion 2. Planted fault: a stale statement document, a stale research file, or a missing
    ADR answer starts a model call on a fault the verb cannot fix."""
    prepared(world, verb)
    commands = LocalCommands(monkeypatch)
    entry_red(commands, needle, entry_output(needle, path, adr))
    assert world.run(verb) == 2
    error = assert_no_dispatch(world, capsys)
    assert path in error, error
    assert "outside this verb's writable scope" in error, error
    if verb == "draft":
        # The draft's own tolerance rides on the environment: the missing answer is only refused
        # where the verb may not wait for it.
        tolerated = stage2.check_adr_answers.TOLERATE_ENV
        assert all(record["env"].get(tolerated) == "demo" for record in commands.of("entry"))


@pytest.mark.parametrize("verb, needle, path, adr", FIXABLE_CASES)
def test_fixable_fault_is_reported_and_proceeds(
    world: World,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    verb: str,
    needle: str,
    path: str,
    adr: bool,
) -> None:
    """Criterion 3. Planted fault: a fixable fault blocks its verb, or is left out of the standard
    error report or of the attempt prompt."""
    prepared(world, verb)
    entry_red(LocalCommands(monkeypatch), needle, entry_output(needle, path, adr))
    assert world.run(verb) == 0
    error = capsys.readouterr().err
    assert error.count(stage2.PREFLIGHT_LABEL) == 1, error
    assert "result: fixable faults reported" in error, error
    if path:
        assert path in error, error
        assert "exited red on fixable paths" in error, error
    else:
        assert "cannot be read from its output" in error and "counts as fixable" in error, error
    prompt = prompt_of(world.calls(model_of(verb))[0])
    if verb == "draft":
        assert "## Earlier attempts' diagnostics" in prompt, prompt
    else:
        assert "## Starting-tree check findings" in prompt, prompt
    assert "exited red" in prompt and "fixable" in prompt, prompt
    if path:
        assert path in prompt, prompt


def test_refusal_preserves_fix_command(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Criterion 4. Planted fault: a stale document date refuses without naming its stamp command."""
    draft_world(world)
    passing_draft(world)
    entry_red(LocalCommands(monkeypatch), "check_frontmatter_current.py", stale_output("docs/WORKFLOW.md"))
    assert world.run("draft") == 2
    error = assert_no_dispatch(world, capsys)
    assert "docs/WORKFLOW.md" in error, error
    assert f"a fix exists: `{FIX_STAMP}`" in error, error


@pytest.mark.parametrize("case", ["empty", "interpreter", "launch-error", "timeout"])
def test_unavailable_or_empty_checks_refuse(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], case: str
) -> None:
    """Criterion 5. Planted fault: an empty selection, a missing interpreter, a launch failure or a
    timeout starts a model call."""
    successful_implementation(world)
    commands = LocalCommands(monkeypatch)
    if case == "empty":
        monkeypatch.setattr(stage2, "entry_gate_selection", lambda: [])
    elif case == "interpreter":
        (world.root / ".venv" / "bin" / "python3").unlink()
    elif case == "launch-error":
        commands.outcomes["entry"] = stage2.CallFailed("sh: could not be started: planted launch fault")
    else:
        commands.outcomes["entry"] = stage2.StepTimedOut("stopped by the runner's tool limit")
    assert world.run("implement") == 2
    error = assert_no_dispatch(world, capsys)
    if case == "empty":
        assert "no cheap document gate is selected" in error, error
    elif case == "interpreter":
        assert "no interpreter" in error, error
    else:
        assert "did not run to the end" in error, error


@pytest.mark.parametrize("verb", ["draft", "implement", "repair"])
def test_green_start_proceeds_for_all_verbs(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], verb: str
) -> None:
    """Criterion 6. Planted fault: a green starting tree blocks a valid route before its call."""
    prepared(world, verb)
    LocalCommands(monkeypatch)
    assert world.run(verb) == 0
    error = capsys.readouterr().err
    assert error.count(stage2.PREFLIGHT_LABEL) == 1, error
    assert "result: green" in error, error
    for gate in stage2.entry_gate_selection():
        assert f"`{gate['id']}` ({gate['enforcement']})" in error, error
    assert world.calls(model_of(verb)), "no model call started on a green tree"


@pytest.mark.parametrize("verb", ["draft", "implement"])
def test_starting_check_does_not_write_tree(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], verb: str
) -> None:
    """Criterion 7. Planted fault: the refusing check stamps a document, prepares a derived file,
    or leaves a tracked change or a draft artifact behind."""
    prepared(world, verb)
    output = stale_output("plans/changes/demo/decisions.md")
    entry_red(LocalCommands(monkeypatch), "check_frontmatter_current.py", output)
    head = git(world.root, "rev-parse", "HEAD")
    findings_before = world.findings.read_bytes()
    plan_before = world.plan.read_bytes() if world.plan.exists() else None
    assert world.run(verb) == 2
    assert_no_dispatch(world, capsys)
    assert git(world.root, "rev-parse", "HEAD") == head, "the refusing check committed"
    assert git(world.root, "status", "--porcelain") == "", "the refusing check wrote the tree"
    assert world.findings.read_bytes() == findings_before, "an attempt entry was written"
    assert (world.plan.read_bytes() if world.plan.exists() else None) == plan_before, "the plan moved"
    assert not (world.root / "plans" / "INDEX.md").exists(), "a derived file was prepared"


def test_report_only_gate_does_not_block(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Criterion 8. Planted fault: a report-only finding prevents a model call, or becomes an
    attempt report."""
    successful_implementation(world)
    entry_red(LocalCommands(monkeypatch), "check_docs.py", REPORT_ONLY_FAULT)
    assert world.run("implement") == 0
    error = capsys.readouterr().err
    assert error.count(stage2.PREFLIGHT_LABEL) == 1, error
    assert "result: green" in error, error
    assert "reported without blocking: `docs-links` exited 1" in error, error
    assert "exited red" not in prompt_of(world.calls("claude")[0])


def test_hand_only_repair_skips_preflight(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Criterion 9. Planted fault: the entry check runs for a repair that makes no model call."""
    seed_tests(world)
    hand_record(world)
    commands = LocalCommands(monkeypatch)
    commands.outcomes["entry"] = (1, stale_output("docs/WORKFLOW.md"))
    baseline = git(world.root, "rev-parse", "HEAD")
    assert world.run("repair") == 0
    error = capsys.readouterr().err
    assert stage2.PREFLIGHT_LABEL not in error, error
    assert commands.of("entry") == [], "the entry check ran for a hand-only repair"
    assert world.calls("codex") == [], "a hand-only repair started a model call"
    assert git(world.root, "rev-parse", "HEAD") != baseline, "the hand listing was not committed"
