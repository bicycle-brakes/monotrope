"""The cloud environment's setup script (tools/cloud-env/setup.sh): Python 3.12 for both repositories.

Bead coding-harness-uxx, change cloud-env-python-312. These tests read tools/cloud-env/setup.sh, which the kit
does not carry, so they live in a file of their own that stays home (scripts/kit/manifest.yaml: tests/ is
bestand), instead of tests/test_ci.py, which travels with the kit.
"""

from __future__ import annotations

import os
import re
import shlex
import shutil
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent


def _stub(path: Path, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("#!/bin/sh\n" + body, encoding="utf-8")
    path.chmod(0o755)


def _fake_venv_python(venv: Path, version: tuple[int, int], log: Path, *, name: str = "") -> None:
    """A venv with a recorded version, linked to an interpreter outside the checkout that reports it."""
    dotted = f"{version[0]}.{version[1]}"
    base = log.parent / "base" / (name or f"python{dotted}")
    _stub(base, f"echo called >> {shlex.quote(str(log))}\necho {dotted}\n")
    (venv / "bin").mkdir(parents=True, exist_ok=True)
    (venv / "bin" / "python").symlink_to(base)
    (venv / "pyvenv.cfg").write_text(f"home = {base.parent}\nversion_info = {dotted}.4\n", encoding="utf-8")


def _cloud_sandbox(tmp_path: Path, *, requirements: bool = True) -> dict[str, Path]:
    """The real cloud setup with `/home/user` redirected and `uv`, `rm` and `bd` stubbed.

    The stubs sit in `$HOME/.local/bin`, which the script itself puts first on PATH.
    A pinned fake bd is present, so nothing is downloaded.
    """
    script = (REPO_ROOT / "tools" / "cloud-env" / "setup.sh").read_text(encoding="utf-8")
    pin = re.search(r"^BD_VERSION=(\S+)$", script, flags=re.M)
    assert pin is not None, "the cloud setup declares no BD_VERSION"
    root, home = tmp_path / "root", tmp_path / "home"
    paths = {
        "home": home,
        "script": tmp_path / "setup.sh",
        "repo": root / "lakeswitch-ai",
        "venv": root / "lakeswitch-ai" / ".venv",
        "uv_log": tmp_path / "uv.log",
        "python_log": tmp_path / "python.log",
    }
    paths["script"].write_text(script.replace("/home/user", str(root)), encoding="utf-8")
    paths["repo"].mkdir(parents=True)
    if requirements:
        (paths["repo"] / "requirements-ci.txt").write_text("", encoding="utf-8")
    bin_dir = home / ".local" / "bin"
    _stub(bin_dir / f"bd-{pin.group(1)}", f"echo 'bd version {pin.group(1)}'\n")
    new_python = "#!/bin/sh\\nexit 0\\n"
    _stub(
        bin_dir / "uv",
        f'echo "$*" >> {shlex.quote(str(paths["uv_log"]))}\n'
        '[ "$1" = venv ] || exit 0\n'
        'for target in "$@"; do :; done\n'
        f'[ ! -e "$target" ] || echo "target existed" >> {shlex.quote(str(paths["uv_log"]))}\n'
        '[ "${FAIL:-}" != venv ] || exit 1\n'
        'mkdir -p "$target/bin"\n'
        f"printf '{new_python}' > \"$target/bin/python\"\n"
        'chmod 755 "$target/bin/python"\n',
    )
    real_rm = shutil.which("rm")
    assert real_rm is not None
    _stub(bin_dir / "rm", f'[ "${{FAIL:-}}" != rm ] || exit 1\nexec {shlex.quote(real_rm)} "$@"\n')
    return paths


def _run_cloud_setup(
    paths: dict[str, Path], *, fail: str = "", trace: bool = False
) -> tuple[subprocess.CompletedProcess[str], list[str]]:
    bash = shutil.which("bash")
    assert bash is not None
    env = {**os.environ, "HOME": str(paths["home"]), "FAIL": fail}
    command = [bash, *(["-x"] if trace else []), str(paths["script"])]
    done = subprocess.run(command, env=env, capture_output=True, text=True, timeout=120, check=False)
    assert done.returncode == 0, done.stderr
    return done, paths["uv_log"].read_text(encoding="utf-8").splitlines()


def _lakeswitch_installs(paths: dict[str, Path]) -> list[str]:
    python = paths["venv"] / "bin" / "python"
    return [
        f"pip install --python {python} -r {paths['repo'] / 'requirements-ci.txt'}",
        f"pip install --python {python} -e {paths['repo']}",
    ]


def test_cloud_setup_installs_python_312(tmp_path: Path) -> None:
    _, calls = _run_cloud_setup(_cloud_sandbox(tmp_path))
    assert [c for c in calls if c.startswith("python ")] == ["python install 3.12"]


def test_cloud_setup_lakeswitch_venv_uses_python_312(tmp_path: Path) -> None:
    paths = _cloud_sandbox(tmp_path)
    _, calls = _run_cloud_setup(paths)
    assert calls[1:] == [f"venv --python 3.12 {paths['venv']}", *_lakeswitch_installs(paths)]


@pytest.mark.parametrize("old", [(3, 11), (3, 13), None], ids=["python-3.11", "python-3.13", "unreadable"])
def test_cloud_setup_replaces_mismatched_lakeswitch_venv(tmp_path: Path, old: tuple[int, int] | None) -> None:
    paths = _cloud_sandbox(tmp_path)
    paths["venv"].mkdir()
    if old is not None:
        _fake_venv_python(paths["venv"], old, paths["python_log"])
    marker = paths["venv"] / "old-package"
    marker.write_text("old", encoding="utf-8")
    _, calls = _run_cloud_setup(paths)
    assert not marker.exists(), "the old environment was not removed"
    # No "target existed" line: the removal came before the creation
    assert calls[1:] == [f"venv --python 3.12 {paths['venv']}", *_lakeswitch_installs(paths)]


def test_cloud_setup_keeps_matching_lakeswitch_venv(tmp_path: Path) -> None:
    paths = _cloud_sandbox(tmp_path)
    _fake_venv_python(paths["venv"], (3, 12), paths["python_log"])
    marker = paths["venv"] / "installed-package"
    marker.write_text("kept", encoding="utf-8")
    interpreter = (paths["venv"] / "bin" / "python").read_text(encoding="utf-8")
    _, calls = _run_cloud_setup(paths)
    assert marker.read_text(encoding="utf-8") == "kept"
    assert (paths["venv"] / "bin" / "python").read_text(encoding="utf-8") == interpreter
    assert calls[1:] == _lakeswitch_installs(paths)


def test_cloud_setup_skips_lakeswitch_venv_without_requirements(tmp_path: Path) -> None:
    paths = _cloud_sandbox(tmp_path, requirements=False)
    _fake_venv_python(paths["venv"], (3, 11), paths["python_log"])
    marker = paths["venv"] / "old-package"
    marker.write_text("old", encoding="utf-8")
    if os.environ.get("STAGE2_PLANT_FAULT"):
        # Planted fault: setup looks at the environment before it looks for requirements-ci.txt
        guard = 'if [ -f "$R/requirements-ci.txt" ]; then'
        script = paths["script"].read_text(encoding="utf-8")
        paths["script"].write_text(script.replace(guard, f'[ -r "$R/.venv/pyvenv.cfg" ]\n{guard}', 1), encoding="utf-8")
    done, calls = _run_cloud_setup(paths, trace=True)
    # The shell trace names every command's arguments; only the PATH line may name the environment
    path_entry = f"{paths['venv']}/bin:"
    touched = [line for line in done.stderr.splitlines() if str(paths["venv"]) in line and path_entry not in line]
    assert not touched, f"the environment was checked: {touched}"
    assert not paths["python_log"].exists(), "the environment's interpreter was run"
    assert marker.read_text(encoding="utf-8") == "old"
    assert calls == ["python install 3.12"]


@pytest.mark.parametrize(("fail", "words"), [("rm", "could not remove"), ("venv", "could not create")])
def test_cloud_setup_reports_venv_failure_and_skips_install(tmp_path: Path, fail: str, words: str) -> None:
    paths = _cloud_sandbox(tmp_path)
    _fake_venv_python(paths["venv"], (3, 11), paths["python_log"])
    done, calls = _run_cloud_setup(paths, fail=fail)
    assert f"{words} {paths['venv']}" in done.stderr, done.stderr
    assert not [c for c in calls if c.startswith("pip ")], f"installed after a failed {fail}: {calls}"


def test_cloud_setup_does_not_trust_a_venv_interpreter_that_merely_exits_zero(tmp_path: Path) -> None:
    """Loop row L1-1. Planted fault: any executable that exits 0 counts as a confirmed 3.12 environment."""
    paths = _cloud_sandbox(tmp_path)
    _stub(paths["venv"] / "bin" / "python", f"echo called >> {shlex.quote(str(paths['python_log']))}\nexit 0\n")
    marker = paths["venv"] / "old-package"
    marker.write_text("old", encoding="utf-8")
    _, calls = _run_cloud_setup(paths)
    assert not marker.exists(), "a venv without a recorded 3.12 was kept"
    assert not paths["python_log"].exists(), "the setup ran an interpreter from inside the checkout"
    assert calls[1:] == [f"venv --python 3.12 {paths['venv']}", *_lakeswitch_installs(paths)]


@pytest.mark.parametrize("name", ["python3.11", "python3.12"], ids=["link-names-3.11", "link-reports-3.11"])
def test_cloud_setup_replaces_venv_when_interpreter_disagrees_with_config(tmp_path: Path, name: str) -> None:
    """Row P6-1. Planted fault: the recorded version alone counts as proof."""
    paths = _cloud_sandbox(tmp_path)
    _fake_venv_python(paths["venv"], (3, 11), paths["python_log"], name=name)
    (paths["venv"] / "pyvenv.cfg").write_text("version_info = 3.12.4\n", encoding="utf-8")
    marker = paths["venv"] / "old-package"
    marker.write_text("old", encoding="utf-8")
    _, calls = _run_cloud_setup(paths)
    assert not marker.exists(), "a mismatched interpreter was retained"
    assert calls[1:] == [f"venv --python 3.12 {paths['venv']}", *_lakeswitch_installs(paths)]


def test_cloud_setup_never_runs_an_interpreter_inside_the_checkout(tmp_path: Path) -> None:
    """Loop row L1-1 holds for a link too: a python3.12 inside the checkout is replaced, not run."""
    paths = _cloud_sandbox(tmp_path)
    inside = paths["repo"] / "tools" / "python3.12"
    _stub(inside, f"echo called >> {shlex.quote(str(paths['python_log']))}\necho 3.12\n")
    (paths["venv"] / "bin").mkdir(parents=True)
    (paths["venv"] / "bin" / "python").symlink_to(inside)
    (paths["venv"] / "pyvenv.cfg").write_text("version_info = 3.12.4\n", encoding="utf-8")
    _, calls = _run_cloud_setup(paths)
    assert not paths["python_log"].exists(), "the setup ran an interpreter from inside the checkout"
    assert calls[1:] == [f"venv --python 3.12 {paths['venv']}", *_lakeswitch_installs(paths)]


def _python_description(document: str) -> str:
    """The text of one description, without Markdown marks and line breaks."""
    text = (REPO_ROOT / "tools" / "cloud-env" / document).read_text(encoding="utf-8")
    if document == "setup.sh":
        text = next(line for line in text.splitlines() if line.startswith("# 1. Python"))
    return " ".join(text.replace("`", "").replace("**", "").split())


@pytest.mark.parametrize(
    "documents",
    [("README.md",), ("setup.sh",), ("README.md", "setup.sh")],
    ids=["readme", "setup-comment", "both-agree"],
)
def test_cloud_python_documentation_describes_actual_interpreter(documents: tuple[str, ...]) -> None:
    """Row P6-2: both descriptions state the versions, the requirements and what a kept venv links to."""
    for document in documents:
        text = _python_description(document)
        assert "lakeswitch-ai requires >=3.12,<3.13" in text, document
        assert re.search(r"coding-harness requires >=3\.12(?!,<|\.?\d)", text), document
        assert "links to a python3.12 outside the checkout" in text, document
        if document == "README.md":
            assert "uv python install 3.12:" in text
            assert "lakeswitch-ai/.venv on Python 3.12" in text
            assert "coding-harness/.venv on Python 3.12" in text
        else:
            assert "Python 3.12 for both venvs" in text
