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


def _fake_venv_python(venv: Path, version: tuple[int, int], log: Path) -> None:
    """A venv that records `version` in its pyvenv.cfg; its interpreter only logs a call.

    The setup reads the recorded version and must not run anything from inside the checkout (loop row
    L1-1), so the interpreter stub writes to `log` if it is ever called.
    """
    _stub(venv / "bin" / "python", f"echo called >> {shlex.quote(str(log))}\nexit 0\n")
    (venv / "pyvenv.cfg").write_text(f"home = /usr/bin\nversion_info = {version[0]}.{version[1]}.4\n", encoding="utf-8")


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


def _run_cloud_setup(paths: dict[str, Path], *, fail: str = "") -> tuple[subprocess.CompletedProcess[str], list[str]]:
    bash = shutil.which("bash")
    assert bash is not None
    env = {**os.environ, "HOME": str(paths["home"]), "FAIL": fail}
    done = subprocess.run(
        [bash, str(paths["script"])], env=env, capture_output=True, text=True, timeout=120, check=False
    )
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
    _, calls = _run_cloud_setup(paths)
    assert not paths["python_log"].exists(), "the environment was checked"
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
