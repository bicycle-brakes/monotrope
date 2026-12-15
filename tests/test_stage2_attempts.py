"""The runner's attempt checkpoints carry their writer's name (spec commit-identity, criterion 13).

The case aims `stage2.checkpoint` at a real temporary repository and reads the commit
message back through the runner's own reader, so the trailer the change promises is the
trailer a checkpoint actually writes — omitting it, or naming another model than the one
whose edits the checkpoint holds, is red here. This file stays home with the runner
tests; it does not travel with the kit.
"""

from __future__ import annotations

import ast
import inspect
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import runner_sources  # noqa: E402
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


def _contributors(root: Path, baseline: str, contributions: list[tuple[str, str, str]], current: str) -> list[str]:
    """The runner's own selection of the models a checkpoint names; its absence fails by name."""
    try:
        select = stage2.checkpoint_contributors
    except AttributeError as error:
        pytest.fail(f"the runner selects no models by the edits the commit holds: {error}")
    return select(root, baseline, contributions, current)


def test_checkpoint_credits_replaced_then_deleted_line(tmp_path: Path, _hermetic_git: None) -> None:
    root, _ = _repo(tmp_path)
    path = root / "README.md"
    path.write_text("original line\n", encoding="utf-8")
    start = stage2.worktree_tree(root)
    path.write_text("intermediate line\n", encoding="utf-8")
    intermediate = stage2.worktree_tree(root)
    path.write_text("", encoding="utf-8")
    assert _contributors(root, start, [("first-model", start, intermediate)], "second-model") == [
        "first-model",
        "second-model",
    ]


def test_checkpoint_names_models_even_when_edits_are_rewritten(tmp_path: Path, _hermetic_git: None) -> None:
    """Q-5 credits all attempts, including rewritten and rolled-back edits."""
    root, baseline = _repo(tmp_path)
    (root / "plans").mkdir()
    start = stage2.worktree_tree(root)
    (root / "plans" / "shared.md").write_text("the first model's sentence\n", encoding="utf-8")
    first = stage2.worktree_tree(root)
    (root / "plans" / "shared.md").write_text("the second model rewrote it whole\n", encoding="utf-8")
    rewritten = _contributors(root, baseline, [("glm-5.3-flash", start, first)], "claude-sonnet-5-5")
    assert rewritten == ["glm-5.3-flash", "claude-sonnet-5-5"], rewritten
    # A first edit that stays beside the second model's is named, in attempt order. The first
    # model's range starts at the tree before its own edit, so it holds only that edit.
    before_kept = stage2.worktree_tree(root)
    (root / "plans" / "kept.md").write_text("the first model's file stays\n", encoding="utf-8")
    kept_tree = stage2.worktree_tree(root)
    (root / "plans" / "other.md").write_text("the second model's file\n", encoding="utf-8")
    survived = _contributors(root, baseline, [("glm-5.3-flash", before_kept, kept_tree)], "claude-sonnet-5-5")
    assert survived == ["glm-5.3-flash", "claude-sonnet-5-5"], survived
    # A rolled-back edit still credits the model that ran.
    (root / "plans" / "kept.md").unlink()
    rolled_back = _contributors(root, baseline, [("glm-5.3-flash", before_kept, kept_tree)], "claude-sonnet-5-5")
    assert rolled_back == ["glm-5.3-flash", "claude-sonnet-5-5"], rolled_back


def test_checkpoint_credits_replaced_intermediate_line(tmp_path: Path, _hermetic_git: None) -> None:
    root, _ = _repo(tmp_path)
    path = root / "README.md"
    path.write_text("original line\n", encoding="utf-8")
    start = stage2.worktree_tree(root)
    path.write_text("intermediate line\n", encoding="utf-8")
    first = stage2.worktree_tree(root)
    path.write_text("final line\n", encoding="utf-8")
    # Compare against the actual starting tree, not the repository's initial commit.
    result = _contributors(root, start, [("first-model", start, first)], "second-model")
    assert result == ["first-model", "second-model"], result


def _assistant_source(function: object) -> tuple[ast.FunctionDef, ast.expr]:
    """The function's AST and the value it hands `checkpoint` as `assistant`."""
    tree = ast.parse(inspect.getsource(function))  # type: ignore[arg-type]
    node = tree.body[0]
    assert isinstance(node, ast.FunctionDef), node
    values = [
        keyword.value
        for call in ast.walk(node)
        if isinstance(call, ast.Call) and runner_sources.name_of(call.func) == "checkpoint"
        for keyword in call.keywords
        if keyword.arg == "assistant"
    ]
    assert len(values) == 1, f"{node.name} hands checkpoint {len(values)} assistant values"
    return node, values[0]


def test_checkpoint_route_check_reads_qualified_names(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """runner-modules criterion 13. Planted fault: a moved caller's qualified `checkpoint` call goes unseen."""
    monkeypatch.setattr(runner_sources, "ROOT", runner_sources.plant(tmp_path, "", ""))
    module = "def draft():\n    stage2_planted.checkpoint(assistant=stage2_planted.other(a, b, c, d))\n"
    (tmp_path / "planted_route.py").write_text(module, encoding="utf-8")
    namespace: dict = {}
    exec(compile(module, str(tmp_path / "planted_route.py"), "exec"), namespace)
    node, value = _assistant_source(namespace["draft"])
    assert node.name == "draft" and isinstance(value, ast.Call)
    assert runner_sources.name_of(value.func) == "other", "the qualified call was not read"


@pytest.mark.parametrize("verb", ["run_attempts", "draft"])
def test_every_checkpoint_route_records_its_models(verb: str) -> None:
    """Both checkpoint routes record models called on the tree (Q-5)."""
    node, value = _assistant_source(getattr(stage2, verb))
    assert (
        isinstance(value, ast.Call)
        and runner_sources.name_of(value.func) == "checkpoint_contributors"
        and len(value.args) == 4
        and isinstance(value.args[2], ast.Name)
    ), f"{verb} hands checkpoint {ast.unparse(value)}, not the recorded models"
    collected = value.args[2].id
    appended = [
        call
        for call in ast.walk(node)
        if isinstance(call, ast.Call)
        and isinstance(call.func, ast.Attribute)
        and call.func.attr == "append"
        and isinstance(call.func.value, ast.Name)
        and call.func.value.id == collected
    ]
    assert appended, f"{verb} never records an attempt in {collected}"


def test_checkpoint_names_model_whose_executable_bit_survives(tmp_path: Path, _hermetic_git: None) -> None:
    root, baseline = _repo(tmp_path)
    before = stage2.worktree_tree(root)
    (root / "notes.md").chmod(0o755)
    after = stage2.worktree_tree(root)
    (root / "provenance.yaml").write_text("paths: []\n# later edit\n", encoding="utf-8")
    assert _contributors(root, baseline, [("first-model", before, after)], "second-model") == [
        "first-model",
        "second-model",
    ]
    (root / "notes.md").chmod(0o644)
    assert _contributors(root, baseline, [("first-model", before, after)], "second-model") == [
        "first-model",
        "second-model",
    ]
