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

import os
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
REGISTRY_FAULT = "BLOCK (1):\n  - plans/changes/demo/plan.md: no readable frontmatter\n"
REPORT_ONLY_FAULT = "docs/README.md: a broken link to plans/INDEX.md\n"
UNATTRIBUTABLE = "gate red\n"
INTERVIEW_OUTPUT = "  - demo (feature): 0 of 3 counted interview record(s) in decisions.md\n"
HANDOFF_OUTPUT = "research-handoff: demo: run abc123 has no inventory record\nresearch-handoff: 1 finding(s)\n"
ENTRY_HEADING = "## Starting-tree check findings (the runner reported them before the first call)"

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
    ("implement", "check_interview_minimums.py", "plans/changes/demo/decisions.md", False),
]
FIXABLE_CASES = [
    ("implement", "check_frontmatter_current.py", "plans/changes/demo/plan.md", False),
    ("draft", "check_frontmatter_current.py", "plans/changes/demo/research.md", False),
    ("draft", "check_criterion_ledger.py", "plans/changes/demo/plan.md", False),
    ("implement", "check_decision_continuity.py", "", False),
]


def stale_output(path: str) -> str:
    """A stale-date finding as `check_frontmatter_current.py` prints it, with its fix command."""
    return f"{path}: stale — updated 2026-09-29 is older than its last change 2026-09-30\nfix: {FIX_STAMP}\n"


def entry_output(needle: str, path: str, adr: bool) -> str:
    """The red output the case's gate answers with: the real dialect of that gate."""
    if adr:
        return ADR_MISSING
    if needle == "check_interview_minimums.py":
        return INTERVIEW_OUTPUT
    if not path:
        return UNATTRIBUTABLE
    if needle == "check_criterion_ledger.py":
        return LEDGER_FAULT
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


def test_full_gate_output_classifies_early_outside_path(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    prepared(world, "implement")
    output = stale_output("plans/changes/demo/research.md") + stale_output("plans/changes/demo/plan.md") * 100
    entry_red(LocalCommands(monkeypatch), "check_frontmatter_current.py", output)
    assert world.run("implement") == 2


def test_scope_read_errors_refuse(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """Row L1-12. Planted fault: a git or provenance read failure escapes instead of refusing by name."""

    def fail(*_args: object, **_kwargs: object) -> None:
        raise OSError("unreadable")

    monkeypatch.setattr(stage2, "_git_output", fail)
    try:
        stage2.draft_entry_scope(world.root, "demo", "HEAD")
    except stage2.Refused as error:
        assert "merge base" in str(error)
    except OSError:
        pytest.fail("an unreadable merge base must refuse, not raise")
    else:
        pytest.fail("unreadable merge base must refuse")
    monkeypatch.setattr(stage2, "_held_prefixes", fail)
    try:
        stage2.implement_entry_scope(world.root, "demo")("docs/example.md")
    except stage2.Refused as error:
        assert "held paths" in str(error)
    except OSError:
        pytest.fail("unreadable held paths must refuse, not raise")
    else:
        pytest.fail("unreadable held paths must refuse")


def test_refusal_excludes_fix_for_other_gate(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    prepared(world, "implement")
    commands = LocalCommands(monkeypatch)

    def outcome(command: list[str]) -> tuple[int, str]:
        if "check_frontmatter_current.py" in command[2]:
            return 1, stale_output("plans/changes/demo/plan.md")
        if "check_criterion_ledger.py" in command[2]:
            return 1, "plans/changes/demo/research.md: fault\n"
        return 0, ""

    commands.outcomes["entry"] = outcome
    assert world.run("implement") == 2
    assert FIX_STAMP not in capsys.readouterr().err


def test_interview_case_exercises_its_own_output() -> None:
    """Row L1-3. Planted fault: the interview case answers with the ADR gate's output instead of its own."""
    case = next(case for case in OUTSIDE_CASES if case[1] == "check_interview_minimums.py")
    _, needle, path, adr = case
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        adr = True
    assert entry_output(needle, path, adr) == INTERVIEW_OUTPUT


@pytest.mark.parametrize(
    "needle, output, path",
    [
        ("check_research_handoff.py", HANDOFF_OUTPUT, "plans/changes/demo/research.md"),
        ("check_interview_minimums.py", INTERVIEW_OUTPUT, "plans/changes/demo/decisions.md"),
    ],
)
def test_unslashed_gate_findings_refuse(
    world: World,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    needle: str,
    output: str,
    path: str,
) -> None:
    """Row L1-2. Planted fault: a finding that names its change, not a path, counts as unreadable."""
    prepared(world, "implement")
    entry_red(LocalCommands(monkeypatch), needle, output)
    assert world.run("implement") == 2
    error = assert_no_dispatch(world, capsys)
    assert f"outside this verb's writable scope: `{path}`" in error, error


def test_a_cited_path_is_not_a_failing_file(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Row L1-2. Planted fault: a neighbour a finding cites refuses a draft that may fix the finding."""
    prepared(world, "draft")
    output = "research-handoff: demo: the neighbours header lacks the required path plans/specs/other/spec.md\n"
    entry_red(LocalCommands(monkeypatch), "check_research_handoff.py", output)
    assert world.run("draft") == 0
    error = capsys.readouterr().err
    assert "exited red on fixable paths: `plans/changes/demo/spec.md`" in error, error


@pytest.mark.parametrize(
    "gate, output, paths",
    [
        (
            "plans-registry",
            "BLOCK (1):\n  - plans/INDEX.md missing\n      Fix: make index\nDRIFT (1):\n  - plans/changes/a/plan.md: x\n",
            ["plans/INDEX.md"],
        ),
        ("frontmatter-current", f"ROADMAP.md: missing\nfix: {FIX_STAMP}\n", ["ROADMAP.md"]),
        (
            "dangling-beads",
            "1 findings:\n  - a/b.md: haengende ID demo-x — im Export nicht bekannt\n",
            ["docs/a/b.md"],
        ),
        (
            "decision-continuity",
            "  - target.md: Decision D-1 missing from the continuity table\n"
            "  - ADR missing: docs/adr/0001-x.md (for D-3)\n",
            ["docs/architecture/target.md", "docs/adr/0001-x.md"],
        ),
        ("adr-answers", ADR_MISSING, ["decisions/answers/demo/adr.yaml"]),
        (
            "interview-minimums",
            "1 finding(s):\n  - demo (ADR change): 1 of 5 counted interview record(s) in decisions.md\n"
            "  - docs/adr/0001-x.md changed, but no change in this diff claims it\n",
            ["plans/changes/demo/decisions.md", "docs/adr/0001-x.md"],
        ),
        (
            "question-context",
            "  - plans/changes/demo/decisions.md: Q-1 — the answered record keeps no context\n",
            ["plans/changes/demo/decisions.md"],
        ),
        ("criterion-ledger", LEDGER_FAULT, ["plans/changes/demo/plan.md"]),
        (
            "research-handoff",
            "research-handoff: demo: open research item abc/H-1 (x): see docs/WORKFLOW.md\n"
            "research-handoff: demo: criterion 2 names an invalid basis reference docs/a.md\n",
            ["plans/changes/demo/decisions.md", "plans/changes/demo/spec.md"],
        ),
    ],
)
def test_each_gate_reader_names_only_the_finding_files(world: World, gate: str, output: str, paths: list[str]) -> None:
    """Row L1-2. Planted fault: a gate's own output format is misread, or a cited path is picked up."""
    assert stage2._gate_failure_paths(world.root, gate, output) == paths


def test_entry_check_has_one_deadline(
    world: World, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Row L1-4. Planted fault: slow gates each take their own limit and nothing bounds their sum."""
    successful_implementation(world)
    commands = LocalCommands(monkeypatch)
    passed = [0.0]
    real_clock = stage2.monotonic_now
    monkeypatch.setattr(stage2, "monotonic_now", lambda: real_clock() + passed[0])

    def slow(_command: list[str]) -> tuple[int, str]:
        passed[0] += 200.0
        return 0, ""

    commands.outcomes["entry"] = slow
    assert world.run("implement") == 0
    error = capsys.readouterr().err
    assert len(commands.of("entry")) < len(stage2.entry_gate_selection()), "no deadline bounded the check"
    assert "gates not run" in error and "count as fixable" in error, error


def test_draft_reports_stand_under_the_starting_tree_heading(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """Row L1-14. Planted fault: the first draft prompt presents the findings as earlier attempts' diagnostics."""
    prepared(world, "draft")
    entry_red(LocalCommands(monkeypatch), "check_criterion_ledger.py", LEDGER_FAULT)
    assert world.run("draft") == 0
    prompt = prompt_of(world.calls("codex")[0])
    assert ENTRY_HEADING in prompt, prompt
    assert "## Earlier attempts' diagnostics" not in prompt, prompt


def test_the_starting_check_runs_through_the_one_gate_executor(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """Row L1-15. Planted fault: the starting-tree check keeps an executor of its own."""
    successful_implementation(world)
    LocalCommands(monkeypatch)
    seen: list[tuple[list[str], int]] = []
    real = stage2.run_gates

    def spy(root, env, key, gates, *args, **kwargs):
        seen.append(([gate["id"] for gate in gates], len(world.calls("claude"))))
        return real(root, env, key, gates, *args, **kwargs)

    monkeypatch.setattr(stage2, "run_gates", spy)
    assert world.run("implement") == 0
    selection = [gate["id"] for gate in stage2.entry_gate_selection()]
    assert (selection, 0) in seen, "the starting-tree check did not run through `run_gates`"


def test_world_calls_show_the_entry_checks_launches(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
    """Row L1-16. Planted fault (STAGE2_PLANT_FAULT=1): `World.calls` hides the check's launches again,
    so a test that asserts no local call no longer sees a gate that ran."""
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        recorded = World.calls

        def hidden(self: World, name: str | None = None) -> list[dict]:
            return [c for c in recorded(self, name) if stage2.STAGE2_ENTRY_PREFLIGHT not in c.get("env", {})]

        monkeypatch.setattr(World, "calls", hidden)
    successful_implementation(world)
    dirty = world.root / "src" / "dirty.py"
    dirty.write_text("dirty = True\n", encoding="utf-8")
    assert world.run("implement") == 2
    assert world.calls() == [], "the entry check ran a gate for a run refused before it"
    dirty.unlink()
    assert world.run("implement") == 0
    launched = [c for c in world.calls("sh") if stage2.STAGE2_ENTRY_PREFLIGHT in c.get("env", {})]
    assert len(launched) == len(stage2.entry_gate_selection()), "the entry check's launches are hidden"
