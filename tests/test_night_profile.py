"""The night profile: sourced asks become denies, and the launcher refuses to wait (plans/changes/night-stall-guard).

The subject is `tools/claude-code/night.py` with its `night-settings.json` fragment and the install
entries of `tools/claude-code/install.sh`. Every run works in a temporary home (`CLAUDE_CONFIG_DIR`
and `HOME`), a temporary project directory and a fake `claude` executable that records its arguments
and the overlay it was given; nothing here touches the maintainer's real `~/.claude` or real settings.
A fake child proves how the launcher constructs the call; actual Claude Code refusal behavior is the
isolated runtime probe the plan names separately, not a test.

The allow-list section (plans/changes/night-allow-list) holds the overlay to the recorded list, the
worktree rules to a matching checkout's absolute `//` root, and the installed `/night` command to its
front-matter contract. Every test names the fault that turns it red.
"""

from __future__ import annotations

import importlib.util
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

REPO = Path(__file__).resolve().parent.parent
NIGHT_PY = REPO / "tools" / "claude-code" / "night.py"
NIGHT_FRAGMENT = REPO / "tools" / "claude-code" / "night-settings.json"
INSTALLER = REPO / "tools" / "claude-code" / "install.sh"
NIGHT_COMMAND = REPO / "tools" / "claude-code" / "commands" / "night.md"

ASK_RULE = "Bash(gh pr merge *)"
DENY_RULE = "Bash(git push *main*)"

# The recorded allow set, as `decisions.md` reads it from the maintainer's
# installed list on 2026-12-04: the shell rules and the non-repository path
# rules. The worktree rules travel separately, by placeholder.
RECORDED_SHELL_RULES = [
    "Bash(python3 scripts/*)",
    "Bash(.venv/bin/python *)",
    "Bash(tools/bd *)",
    "Bash(tools/pi/*)",
    "Bash(bash tools/*)",
    "Bash(make *)",
    "Bash(cargo build *)",
    "Bash(cargo test *)",
    "Bash(cargo check *)",
    "Bash(cargo fmt *)",
    "Bash(cargo clippy *)",
    "Bash(git status *)",
    "Bash(git diff *)",
    "Bash(git log *)",
    "Bash(git add *)",
    "Bash(git commit *)",
    "Bash(git fetch *)",
    "Bash(git merge *)",
    "Bash(git push *)",
    "Bash(git worktree *)",
    "Bash(git rev-parse *)",
    "Bash(git show *)",
    "Bash(git branch *)",
    "Bash(gh pr create *)",
    "Bash(gh pr view *)",
    "Bash(gh pr list *)",
    "Bash(gh pr checks *)",
    "Bash(gh run view *)",
    "Bash(gh run list *)",
    "Bash(caffeinate *)",
    "Bash(sleep *)",
    "Bash(mkdir *)",
    "Bash(ls *)",
    "Bash(ps *)",
    "Bash(date *)",
    "Bash(date)",
    "Bash(cat *)",
    "Bash(grep *)",
    "Bash(/usr/bin/grep *)",
    "Bash(head *)",
    "Bash(tail *)",
    "Bash(wc *)",
    "Bash(set -o pipefail*)",
]
RECORDED_PATH_RULES = [
    "Read(~/.local/state/coding-harness/**)",
    "Edit(~/.local/state/coding-harness/**)",
    "Read(~/.claude/**)",
]
RECORDED_ALLOW = RECORDED_SHELL_RULES + RECORDED_PATH_RULES
WORKTREE_PLACEHOLDER = "__NIGHT_WORKTREE_ROOT__"
WORKTREE_EDIT = f"Edit(//{WORKTREE_PLACEHOLDER}/**)"
WORKTREE_WRITE = f"Write(//{WORKTREE_PLACEHOLDER}/**)"

# This repository's identity, as the fragment lists it: the worktree fixtures use
# SSH and HTTPS spellings of the same host, owner and name.
LISTED_ORIGIN_SSH = "git@github.com:bicycle-brakes/monotrope.git"
LISTED_ORIGIN_HTTPS = "https://github.com/bicycle-brakes/monotrope.git"

# A fake `claude`: it records its argv, copies the overlay it was handed, notes that the overlay still
# existed while it ran (and the permission mode of its directory), and exits with CLAUDE_FAKE_EXIT.
FAKE_CLAUDE = """\
#!/usr/bin/env python3
import os
import shlex

import shutil
import sys

args = sys.argv[1:]
record = os.environ["CLAUDE_FAKE_RECORD"]
with open(record + ".argv", "w", encoding="utf-8") as handle:
    handle.write("\\n".join(args))
overlay = args[args.index("--settings") + 1] if "--settings" in args else None
if overlay is not None:
    shutil.copyfile(overlay, record + ".overlay.json")
    mode = oct(os.stat(os.path.dirname(overlay)).st_mode & 0o777)
    with open(record + ".lifetime", "w", encoding="utf-8") as handle:
        handle.write(f"{os.path.exists(overlay)} {mode}")
sys.exit(int(os.environ.get("CLAUDE_FAKE_EXIT", "0")))
"""

_spec = importlib.util.spec_from_file_location("night_profile_module", NIGHT_PY)
night = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(night)


@pytest.fixture
def workspace(tmp_path: Path) -> SimpleNamespace:
    """A temporary home, a plain (non-Git) project directory and the fake `claude` on the PATH."""
    home = tmp_path / "home"
    project = tmp_path / "project"
    bin_dir = tmp_path / "bin"
    for directory in (home, project, bin_dir):
        directory.mkdir()
    fake = bin_dir / "claude"
    fake.write_text(FAKE_CLAUDE, encoding="utf-8")
    fake.chmod(0o755)
    env = dict(os.environ)
    env["HOME"] = str(home)
    env["CLAUDE_CONFIG_DIR"] = str(home / ".claude")
    env["PATH"] = f"{bin_dir}{os.pathsep}{env.get('PATH', '')}"
    env["CLAUDE_FAKE_RECORD"] = str(tmp_path / "record")
    return SimpleNamespace(
        home=home,
        project=project,
        bin_dir=bin_dir,
        env=env,
        record=tmp_path / "record",
    )


def installer_env(home: Path, profile: Path | None = None) -> dict[str, str]:
    """The installer's environment: a temporary home, and a profile only when the test names one.

    The caller's own `CLAUDE_CONFIG_DIR` and `HARNESS_UNATTENDED` never reach the run, so an
    install under test can never write into the profile of the session running the suite.
    """
    env = {key: value for key, value in os.environ.items() if key not in ("CLAUDE_CONFIG_DIR", "HARNESS_UNATTENDED")}
    env["HOME"] = str(home)
    if profile is not None:
        env["CLAUDE_CONFIG_DIR"] = str(profile)
    return env


def user_settings(ws: SimpleNamespace) -> Path:
    return ws.home / ".claude" / "settings.json"


def project_settings(ws: SimpleNamespace) -> Path:
    return ws.project / ".claude" / "settings.json"


def local_settings(ws: SimpleNamespace) -> Path:
    return ws.project / ".claude" / "settings.local.json"


def write_settings(path: Path, data: dict) -> bytes:
    """Write a settings fixture and return its bytes, so a test can hold the file against rewrites."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return path.read_bytes()


def run_night(ws: SimpleNamespace, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(NIGHT_PY), *args],
        capture_output=True,
        text=True,
        env=ws.env,
        cwd=str(cwd or ws.project),
        timeout=60,
        check=False,
    )


def recorded(ws: SimpleNamespace, suffix: str) -> Path:
    return ws.record.with_name(ws.record.name + suffix)


def launched_argv(ws: SimpleNamespace) -> list[str]:
    return recorded(ws, ".argv").read_text(encoding="utf-8").split("\n")


def recorded_overlay(ws: SimpleNamespace) -> dict:
    return json.loads(recorded(ws, ".overlay.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("scope", ["user", "project", "local", "all"])
def test_inherited_asks_become_denies(workspace: SimpleNamespace, scope: str) -> None:
    """Criterion 1: an explicit ask rule in any supported scope is a deny rule in the night settings, not an ask."""
    targets = {
        "user": [user_settings(workspace)],
        "project": [project_settings(workspace)],
        "local": [local_settings(workspace)],
        "all": [user_settings(workspace), project_settings(workspace), local_settings(workspace)],
    }[scope]
    for path in targets:
        write_settings(path, {"permissions": {"ask": [ASK_RULE]}})
    done = run_night(workspace, "-p", "night check")
    assert done.returncode == 0, done.stderr
    overlay = recorded_overlay(workspace)
    assert overlay["permissions"]["defaultMode"] == "dontAsk"
    assert "ask" not in overlay["permissions"], "an inherited ask survived as an ask in the night settings"
    assert overlay["permissions"]["deny"] == ["Bash(git config *)", "Bash(git -c *)", ASK_RULE]


def test_launcher_forces_noninteractive_permissions(workspace: SimpleNamespace) -> None:
    """Criterion 2, test half: the launched call and the overlay leave no interactive permission wait."""
    write_settings(
        user_settings(workspace),
        {"statusLine": {"type": "command"}, "permissions": {"ask": [ASK_RULE], "deny": [DENY_RULE]}},
    )
    write_settings(local_settings(workspace), {"permissions": {"deny": ["Bash(rm -rf /)"]}})
    passthrough = ["-p", "night work", "--model", "sonnet"]
    done = run_night(workspace, *passthrough)
    assert done.returncode == 0, done.stderr
    argv = launched_argv(workspace)
    assert argv[0] == "--settings" and Path(argv[1]).name == "settings.json"
    assert argv[2:4] == ["--permission-mode", "dontAsk"]
    assert argv[4:] == passthrough
    overlay = recorded_overlay(workspace)
    assert overlay["permissions"]["defaultMode"] == "dontAsk"
    assert "ask" not in overlay["permissions"]
    # The allow rules come only from the fragment: outside a repository checkout the
    # overlay carries exactly the recorded non-repository list, no blanket allows beyond it.
    assert overlay["permissions"]["allow"] == RECORDED_ALLOW
    deny = overlay["permissions"]["deny"]
    assert len(deny) == len(set(deny)), "the overlay repeats a deny rule"
    assert set(deny) == {ASK_RULE, DENY_RULE, "Bash(rm -rf /)", "Bash(git config *)", "Bash(git -c *)"}
    assert set(overlay) == {"permissions"}, "inherited non-permission settings must stay in their native layers"
    assert recorded(workspace, ".lifetime").read_text(encoding="utf-8") == "True 0o700"
    assert not Path(argv[1]).exists(), "the overlay outlived the child"
    assert not Path(argv[1]).parent.exists(), "the private overlay directory outlived the child"


def test_day_permissions_remain_intact(workspace: SimpleNamespace) -> None:
    """Criterion 5: the night run keeps every unrelated day brake and rewrites no source file.

    The day fixture carries the narrowed merge asks beside the unrelated brakes — the alias and
    main-push asks, the Codex ask, the Omnigent ask and denies. None of them may disappear, no
    existing denial may be relaxed, and the day files must survive byte for byte.
    """
    day_user = {
        "permissions": {
            "ask": [
                "Bash(gh pr merge *)",
                "Bash(gh alias set *)",
                "Bash(git push *main*)",
                "Bash(codex *)",
                "mcp__omnigent__sys_advise_models",
            ],
            "deny": ["mcp__omnigent__sys_os_shell", "Edit(//**/.omnigent/config.yaml)"],
        }
    }
    day_project = {"statusLine": {"type": "command"}, "permissions": {"ask": ["Bash(gh -* pr merge*)"]}}
    day_local = {"permissions": {"deny": ["mcp__omnigent__sys_os_edit"]}}
    sources = (
        (user_settings(workspace), day_user),
        (project_settings(workspace), day_project),
        (local_settings(workspace), day_local),
    )
    before = {path: write_settings(path, data) for path, data in sources}
    done = run_night(workspace, "-p", "night check")
    assert done.returncode == 0, done.stderr
    for path, content in before.items():
        assert path.read_bytes() == content, f"the night run rewrote the day settings at {path}"
    deny = recorded_overlay(workspace)["permissions"]["deny"]
    for rule in (
        "Bash(gh alias set *)",
        "Bash(git push *main*)",
        "Bash(codex *)",
        "mcp__omnigent__sys_advise_models",
        "mcp__omnigent__sys_os_shell",
        "mcp__omnigent__sys_os_edit",
        "Edit(//**/.omnigent/config.yaml)",
        "Bash(gh pr merge *)",
        "Bash(gh -* pr merge*)",
    ):
        assert rule in deny, f"the night settings lost the day brake {rule!r}"


CONFLICTING_ARGS = (
    "--settings other.json",
    "--settings=other.json",
    "--permission-mode default",
    "--permission-mode=bypassPermissions",
    "--dangerously-skip-permissions",
)
BROKEN_SETTINGS = ("not-json", "not-object", "ask-not-list", "unreadable")


@pytest.mark.parametrize("case", [*CONFLICTING_ARGS, *BROKEN_SETTINGS])
def test_activation_is_scoped_and_refuses_invalid_overrides(workspace: SimpleNamespace, case: str) -> None:
    """Criterion 6: the selection binds one invocation; a conflicting argument or a broken settings
    file never starts Claude Code."""
    before = write_settings(user_settings(workspace), {"permissions": {"ask": [ASK_RULE]}})
    good = run_night(workspace, "-p", "night check")
    assert good.returncode == 0, good.stderr
    for suffix in (".argv", ".overlay.json", ".lifetime"):
        recorded(workspace, suffix).unlink(missing_ok=True)

    refusal_args = ["-p", "night check"]
    path = user_settings(workspace)
    if case in BROKEN_SETTINGS:
        if case == "not-json":
            path.write_text("{not json", encoding="utf-8")
        elif case == "not-object":
            path.write_text("[]", encoding="utf-8")
        elif case == "ask-not-list":
            write_settings(path, {"permissions": {"ask": [ASK_RULE, 5]}})
        else:
            path.unlink()
            path.mkdir()  # a directory where a readable settings file must be
    else:
        refusal_args += case.split()
    done = run_night(workspace, *refusal_args)
    assert done.returncode != 0, f"{case!r} silently replaced or ignored the night profile"
    assert not recorded(workspace, ".argv").exists(), f"claude started despite {case!r}"
    if case in BROKEN_SETTINGS:
        assert str(path) in done.stderr, done.stderr
    else:
        assert case.split()[0].split("=")[0] in done.stderr
        assert path.read_bytes() == before, "the refusal run changed the day settings"


@pytest.mark.parametrize("absent", ["user", "project", "local", "none"])
def test_a_missing_optional_layer_is_read_as_absent(workspace: SimpleNamespace, absent: str) -> None:
    """Absent settings layers are read as absent, and the profile still starts (plan step 2)."""
    layers = {
        "user": (user_settings(workspace), {"permissions": {"ask": [ASK_RULE]}}),
        "project": (project_settings(workspace), {"permissions": {"deny": [DENY_RULE]}}),
        "local": (local_settings(workspace), {"permissions": {"deny": ["mcp__omnigent__sys_os_shell"]}}),
    }
    expected: set[str] = {"Bash(git config *)", "Bash(git -c *)"}
    for scope, (path, data) in layers.items():
        if absent not in ("none", scope):
            write_settings(path, data)
            rules = data["permissions"]
            expected.update(rules.get("ask", []), rules.get("deny", []))
    done = run_night(workspace, "-p", "night check")
    assert done.returncode == 0, done.stderr
    overlay = recorded_overlay(workspace)
    deny = overlay["permissions"]["deny"]
    assert set(deny) == expected
    assert len(deny) == len(set(deny)), "the overlay repeats a deny rule"
    assert overlay["permissions"]["defaultMode"] == "dontAsk"


def test_a_failing_child_is_forwarded_and_the_overlay_is_cleaned(workspace: SimpleNamespace) -> None:
    """The launcher forwards the child's exit status and removes the overlay afterwards (plan step 2)."""
    write_settings(user_settings(workspace), {"permissions": {"ask": [ASK_RULE]}})
    workspace.env["CLAUDE_FAKE_EXIT"] = "7"
    done = run_night(workspace, "-p", "night check")
    assert done.returncode == 7, done.stderr
    overlay_path = launched_argv(workspace)[1]
    assert recorded(workspace, ".lifetime").read_text(encoding="utf-8").startswith("True")
    assert not Path(overlay_path).exists(), "the overlay outlived a failing child"
    assert not Path(overlay_path).parent.exists(), "the private overlay directory outlived a failing child"


def test_the_project_root_is_the_git_worktree_or_the_working_directory(
    workspace: SimpleNamespace, tmp_path: Path
) -> None:
    """Inside Git the launcher reads the worktree's `.claude/settings.json`; the plain-directory runs are the else-branch."""
    repo = tmp_path / "repo"
    (repo / "sub").mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(repo)], capture_output=True, timeout=60, check=True)
    write_settings(repo / ".claude" / "settings.json", {"permissions": {"ask": [ASK_RULE]}})
    done = run_night(workspace, "-p", "night check", cwd=repo / "sub")
    assert done.returncode == 0, done.stderr
    assert recorded_overlay(workspace)["permissions"]["deny"] == ["Bash(git config *)", "Bash(git -c *)", ASK_RULE]


def test_the_night_fragment_carries_the_mode_and_no_ask() -> None:
    """The fragment is the night contract: `dontAsk`, no asks; a hand-added ask rule is refused."""
    fragment = json.loads(NIGHT_FRAGMENT.read_text(encoding="utf-8"))
    permissions = fragment["permissions"]
    assert permissions["defaultMode"] == "dontAsk"
    assert "ask" not in permissions
    assert night.WORKTREE_PLACEHOLDER == WORKTREE_PLACEHOLDER, "the placeholder these tests hold is the launcher's"
    with pytest.raises(ValueError):
        night.build_overlay({**fragment, "permissions": {**permissions, "ask": [ASK_RULE]}}, [])


def test_install_backup_and_check_cover_night_assets(tmp_path: Path) -> None:
    """Criterion 7: install copies both night assets through the existing backup/check mechanism.

    A rerun changes nothing, --check reports drift and writes nothing, a replaced asset keeps its
    previous contents beside it, and a fresh home is reported missing without being created.
    """
    home = tmp_path / "home"
    home.mkdir()
    env = installer_env(home)
    installed = home / ".claude"

    def installer(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["/bin/bash", str(INSTALLER), *args],
            capture_output=True,
            text=True,
            env=env,
            timeout=120,
            check=False,
        )

    def listing() -> list[str]:
        return sorted(path.name for path in installed.iterdir())

    assert installer().returncode == 0
    fragment_source = NIGHT_FRAGMENT.read_text(encoding="utf-8")
    installed_night_py = (installed / "night.py").read_text(encoding="utf-8")
    installed_fragment = (installed / "night-settings.json").read_text(encoding="utf-8")
    assert installed_night_py == NIGHT_PY.read_text(encoding="utf-8")
    assert installed_fragment == fragment_source
    assert (installed / "statusline.sh").exists(), "the night assets displaced the usual files"
    assert isinstance(json.loads((installed / "settings.json").read_text(encoding="utf-8")), dict)

    assert installer().returncode == 0, "a rerun failed"
    assert not list(installed.glob("night*.bak-*")), "a rerun that changed nothing made a backup"
    in_sync = listing()
    checked = installer("--check")
    assert checked.returncode == 0, checked.stdout + checked.stderr
    assert listing() == in_sync, "--check wrote files"

    drifted = '{\n  "permissions": {\n    "defaultMode": "default"\n  }\n}\n'
    (installed / "night-settings.json").write_text(drifted, encoding="utf-8")
    checked = installer("--check")
    assert checked.returncode == 1
    assert "differs" in checked.stdout and "night-settings.json" in checked.stdout
    assert listing() == in_sync, "--check wrote files"

    assert installer().returncode == 0
    backups = list(installed.glob("night-settings.json.bak-*"))
    assert len(backups) == 1 and backups[0].read_text(encoding="utf-8") == drifted, "the previous contents were lost"
    assert (installed / "night-settings.json").read_text(encoding="utf-8") == fragment_source

    fresh = tmp_path / "fresh-home"
    fresh.mkdir()
    env = installer_env(fresh)
    checked = installer("--check")
    assert checked.returncode == 1
    assert "missing" in checked.stdout and "night.py" in checked.stdout and "night-settings.json" in checked.stdout
    assert not (fresh / ".claude").exists(), "the check created the target"


@pytest.mark.parametrize("permissions", [None, [], "dontAsk", 42])
def test_malformed_fragment_permissions_are_refused(workspace: SimpleNamespace, permissions: object) -> None:
    """An installed fragment with a malformed permissions value fails before launch."""
    launcher = workspace.home / "night.py"
    launcher.write_bytes(NIGHT_PY.read_bytes())
    write_settings(launcher.with_name("night-settings.json"), {"permissions": permissions})
    done = subprocess.run(
        [sys.executable, str(launcher)],
        cwd=workspace.project,
        env=workspace.env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert done.returncode == 3, done.stderr
    assert "permissions" in done.stderr and "not an object" in done.stderr
    assert "Traceback" not in done.stderr
    assert not recorded(workspace, ".argv").exists()


@pytest.mark.parametrize("failure", [PermissionError("not executable"), OSError("launch failed")])
def test_child_launch_errors_are_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], failure: OSError
) -> None:
    """OS launch errors use the launcher diagnostic and 127, and clean the overlay."""
    monkeypatch.setattr(night, "project_root", lambda _cwd: tmp_path)
    monkeypatch.setattr(night, "user_settings_path", lambda: tmp_path / "absent.json")
    overlays = []

    def fail_launch(argv: list[str], **_kwargs: object) -> None:
        if argv[0] == night.CLAUDE:  # the launcher also asks Git for the origin
            overlays.append(Path(argv[2]))
        raise failure

    monkeypatch.setattr(night.subprocess, "run", fail_launch)
    try:
        result = night.main([])
    except OSError as exc:
        pytest.fail(f"launcher must report OS launch errors with exit 127, raised {exc!r}")
    assert result == 127
    assert "night.py:" in capsys.readouterr().err
    assert len(overlays) == 1
    assert not overlays[0].parent.exists()


# ---------------------------------------------------------------------------
# The recorded allow list (plans/changes/night-allow-list)
# ---------------------------------------------------------------------------


def git_repo(path: Path, origin: str | None) -> Path:
    """A plain Git repository with the given origin URL, or with none."""
    path.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-q", str(path)], capture_output=True, timeout=60, check=True)
    if origin:
        subprocess.run(
            ["git", "-C", str(path), "remote", "add", "origin", origin],
            capture_output=True,
            timeout=60,
            check=True,
        )
    return path


def git_toplevel(path: Path) -> str:
    """The repository's toplevel, as Git itself spells it (the rule must match this)."""
    done = subprocess.run(
        ["git", "-C", str(path), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        timeout=60,
        check=True,
    )
    return done.stdout.strip()


def test_overlay_carries_recorded_allow_set(workspace: SimpleNamespace) -> None:
    """Criterion 1: the overlay's shell and non-repository path allows equal the recorded list.

    The fault: a recorded rule is missing from the fragment, or another such rule is added —
    outside a repository checkout the overlay must carry exactly the list `decisions.md`
    records for 2026-12-04, and nothing else.
    """
    fragment = json.loads(NIGHT_FRAGMENT.read_text(encoding="utf-8"))
    assert fragment["permissions"]["allow"], "the fragment carries no allow rules at all"
    done = run_night(workspace, "-p", "night check")
    assert done.returncode == 0, done.stderr
    allow = recorded_overlay(workspace)["permissions"]["allow"]
    assert sorted(allow) == sorted(RECORDED_ALLOW), allow
    assert len(allow) == len(set(allow)), "the overlay repeats an allow rule"


@pytest.mark.parametrize("origin", [LISTED_ORIGIN_SSH, LISTED_ORIGIN_HTTPS], ids=["ssh", "https"])
def test_matching_origin_worktree_rules_use_absolute_root(
    workspace: SimpleNamespace, tmp_path: Path, origin: str
) -> None:
    """Criterion 2: a listed origin's worktree gets Edit and Write on its absolute `//` root.

    The fault: either rule is absent, spelled relative to the temporary overlay (a single
    leading slash), left as the placeholder, or scoped to a different root.
    """
    repo = git_repo(tmp_path / "clone", origin)
    top = git_toplevel(repo)
    done = run_night(workspace, "-p", "night check", cwd=repo)
    assert done.returncode == 0, done.stderr
    allow = recorded_overlay(workspace)["permissions"]["allow"]
    assert f"Edit(//{top.lstrip('/')}/**)" in allow, allow
    assert not any(rule.startswith("Write(") for rule in allow), allow
    for rule in RECORDED_ALLOW:
        assert rule in allow, f"the recorded rule {rule!r} was displaced by the worktree rules"
    assert not any(WORKTREE_PLACEHOLDER in rule for rule in allow), "the placeholder itself survived into the overlay"


def test_overlay_preserves_trailing_space_in_worktree_root(workspace: SimpleNamespace, tmp_path: Path) -> None:
    repo = git_repo(tmp_path / "checkout ", LISTED_ORIGIN_SSH)
    done = run_night(workspace, "-p", "night check", cwd=repo)
    assert done.returncode == 0, done.stderr
    allow = recorded_overlay(workspace)["permissions"]["allow"]
    assert f"Edit(//{str(repo).lstrip('/')}/**)" in allow


@pytest.mark.parametrize(
    "origin",
    [None, "", "https://github.com/other-owner/other-repo.git", "../just-a-sibling"],
    ids=["non-git", "no-origin", "other-origin", "unparsable-origin"],
)
def test_other_origins_and_non_git_have_no_repository_allow(
    workspace: SimpleNamespace, tmp_path: Path, origin: str | None
) -> None:
    """Criterion 3: no repository-scoped allow rule outside a matching checkout.

    The fault: a directory that is not a Git checkout, or one whose origin is missing,
    unreadable or different, still receives a worktree-scoped rule.
    """
    if origin is None:
        repo = tmp_path / "plain"  # exists, but is no Git checkout at all
        repo.mkdir()
    else:
        repo = git_repo(tmp_path / "clone", origin)
    done = run_night(workspace, "-p", "night check", cwd=repo)
    assert done.returncode == 0, done.stderr
    allow = recorded_overlay(workspace)["permissions"]["allow"]
    assert allow == RECORDED_ALLOW, f"a nonmatching checkout received repository rules: {allow}"


def test_fragment_has_no_personal_checkout_path() -> None:
    """Criterion 4: the fragment names no maintainer-specific home or checkout path.

    The fault: a literal personal path occurs in the fragment — the worktree is named only
    by the placeholder, and the user paths only by the `~` spelling every profile shares.
    """
    text = NIGHT_FRAGMENT.read_text(encoding="utf-8")
    assert "/Users/" not in text, "a literal checkout or home path is embedded"
    assert "mikypiky" not in text, "a literal personal path is embedded"
    assert WORKTREE_PLACEHOLDER in text, "the worktree rules carry no placeholder"


def test_sourced_denies_and_asks_are_preserved(workspace: SimpleNamespace) -> None:
    """Criterion 5: sourced denies and asks-as-denies stay effective beside the allow rules.

    The fault: a sourced deny or ask is lost, or dropped where an allow overlaps it —
    `Bash(wc *)` is both recorded as an allow and asked in a layer; the overlay must carry
    the denial anyway, because a deny wins over an overlapping allow.
    """
    write_settings(
        user_settings(workspace),
        {"permissions": {"deny": ["Bash(git push *main*)", "Bash(git status)"]}},
    )
    write_settings(
        local_settings(workspace),
        {"permissions": {"ask": ["Bash(wc *)", "Edit(//**/.omnigent/config.yaml)"]}},
    )
    done = run_night(workspace, "-p", "night check")
    assert done.returncode == 0, done.stderr
    permissions = recorded_overlay(workspace)["permissions"]
    assert permissions["deny"] == [
        "Bash(git config *)",
        "Bash(git -c *)",
        "Bash(git push *main*)",
        "Bash(git status)",
        "Bash(wc *)",
        "Edit(//**/.omnigent/config.yaml)",
    ]
    assert permissions["allow"] == RECORDED_ALLOW, "the recorded allow list changed alongside the brakes"
    assert "ask" not in permissions, "a sourced ask survived as an ask"
    assert permissions["defaultMode"] == "dontAsk"


def test_leading_flag_message_is_prompt_text(workspace: SimpleNamespace) -> None:
    """Criterion 9: a start message that begins with a hyphen stays prompt text after `--`.

    The fault: the launcher or Claude Code reads the message as an option — the launcher
    must check profile flags only before the separator and forward the separator itself,
    so `claude` receives the message after `--`.
    """
    done = run_night(workspace, "--", "--settings", "other.json", "--dangerously-skip-permissions")
    assert done.returncode == 0, done.stderr
    argv = launched_argv(workspace)
    assert argv[0] == "--settings" and argv[2:4] == ["--permission-mode", "dontAsk"]
    assert argv[4:] == ["--", "--settings", "other.json", "--dangerously-skip-permissions"], (
        "the flag-shaped words reached claude as prompt text, after the separator"
    )
    for suffix in (".argv", ".overlay.json", ".lifetime"):
        recorded(workspace, suffix).unlink(missing_ok=True)
    refused = run_night(workspace, "--settings", "other.json")
    assert refused.returncode == 2
    assert "--settings" in refused.stderr
    assert not recorded(workspace, ".argv").exists(), "the option before the separator replaced the profile"


def test_night_command_disables_model_invocation() -> None:
    """Criterion 10: only the person invokes /night — the front matter switches model invocation off.

    The fault: the front matter allows the model to invoke the command (the flag missing,
    false or misspelled), or the command stops calling the checked entry point.
    """
    text = NIGHT_COMMAND.read_text(encoding="utf-8")
    lines = text.splitlines()
    assert lines[0] == "---", "the command carries front matter"
    front = yaml.safe_load("\n".join(lines[1 : lines.index("---", 1)]))
    assert front["disable-model-invocation"] is True, "the model may invoke /night"
    assert isinstance(front.get("description"), str) and front["description"].strip()
    assert front.get("argument-hint"), "the command names its argument"
    assert "night_session.py" in text, "the command must call the checked entry point"


def test_install_backs_up_night_command_and_fragment(tmp_path: Path) -> None:
    """Criterion 12: the install lays down the /night command and the fragment, backing up differing files.

    The fault: an installed asset is missing after the install, or a differing prior file is
    overwritten without its backup beside it.
    """
    home = tmp_path / "home"
    home.mkdir()
    installed = home / ".claude"
    source_command = NIGHT_COMMAND.read_text(encoding="utf-8")
    source_fragment = NIGHT_FRAGMENT.read_text(encoding="utf-8")

    def installer() -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["/bin/bash", str(INSTALLER)],
            capture_output=True,
            text=True,
            env=installer_env(home),
            timeout=120,
            check=False,
        )

    # A first install on a new machine: the profile has no commands directory yet.
    assert not (installed / "commands").exists()
    first = installer()
    assert first.returncode == 0, first.stderr
    assert (installed / "commands" / "night.md").read_text(encoding="utf-8") == source_command, (
        "a fresh profile did not receive the command"
    )
    assert (installed / "night-settings.json").read_text(encoding="utf-8") == source_fragment

    old_command = "---\ndescription: alt\n---\nold body\n"
    old_fragment = '{\n  "permissions": {}\n}\n'
    (installed / "commands" / "night.md").write_text(old_command, encoding="utf-8")
    (installed / "night-settings.json").write_text(old_fragment, encoding="utf-8")

    assert installer().returncode == 0
    assert (installed / "commands" / "night.md").read_text(encoding="utf-8") == source_command
    assert (installed / "night-settings.json").read_text(encoding="utf-8") == source_fragment
    (command_backup,) = installed.glob("commands/night.md.bak-*")
    (fragment_backup,) = installed.glob("night-settings.json.bak-*")
    assert command_backup.read_text(encoding="utf-8") == old_command, "the prior command was lost"
    assert fragment_backup.read_text(encoding="utf-8") == old_fragment, "the prior fragment was lost"

    (installed / "commands" / "night.md").unlink()
    assert installer().returncode == 0, "a rerun failed"
    assert (installed / "commands" / "night.md").read_text(encoding="utf-8") == source_command, (
        "the missing asset was not installed again"
    )
    assert len(list(installed.glob("commands/night.md.bak-*"))) == 1, "an unchanged rerun made another backup"


NIGHT_ASSETS = ("commands/night.md", "night.py", "night_session.py", "terminal_dispatch.py", "night-settings.json")


def test_installed_entry_point_runs_outside_the_checkout(tmp_path: Path) -> None:
    """The installed /night command calls the entry point installed beside the launcher.

    The fault: the command runs `scripts/night_session.py` relative to the invoking directory,
    or the installer does not lay the entry point (and the dispatch module it imports) into
    the profile — then any directory that is not this checkout stops with Python's
    missing-file error instead of the entry point's own explanation.
    """
    home = tmp_path / "home"
    home.mkdir()
    env = installer_env(home)
    done = subprocess.run(
        ["/bin/bash", str(INSTALLER)], capture_output=True, text=True, env=env, timeout=120, check=False
    )
    assert done.returncode == 0, done.stderr
    installed = home / ".claude"
    for name in ("night_session.py", "terminal_dispatch.py"):
        source = (REPO / "scripts" / name).read_bytes()
        assert (installed / name).is_file() and (installed / name).read_bytes() == source, f"{name} is not installed"
    command = (installed / "commands" / "night.md").read_text(encoding="utf-8")
    assert "scripts/night_session.py" not in command, "the command still calls a checkout-relative entry point"
    assert '"${CLAUDE_CONFIG_DIR:-$HOME/.claude}/night_session.py"' in command

    elsewhere = tmp_path / "elsewhere"  # no checkout of any listed repository
    elsewhere.mkdir()
    ran = subprocess.run(
        [sys.executable, str(installed / "night_session.py"), "--stdin"],
        input="continue the change\n",
        cwd=elsewhere,
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
        check=False,
    )
    assert ran.returncode == 2, ran.stdout + ran.stderr
    assert ran.stderr.startswith("/night"), f"the installed entry point did not answer itself: {ran.stderr}"
    assert "Traceback" not in ran.stderr and "can't open file" not in ran.stderr


def test_installer_installs_entrypoint_in_selected_profile(tmp_path: Path) -> None:
    """The installer writes into the caller's `$CLAUDE_CONFIG_DIR`, where /night and its launcher are looked up.

    The fault: the install writes only `~/.claude`, so a session on another profile finds
    neither the command, the launcher nor the fragment.
    """
    home = tmp_path / "home"
    home.mkdir()
    profile = tmp_path / "custom profile"
    result = subprocess.run(
        ["/bin/bash", str(INSTALLER)],
        capture_output=True,
        text=True,
        env=installer_env(home, profile),
        timeout=120,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    for name in NIGHT_ASSETS:
        assert (profile / name).is_file(), f"{name} is missing from the selected profile"
    assert not (home / ".claude").exists(), "the install wrote into ~/.claude instead of the selected profile"


def test_upgrade_of_a_default_install_leaves_one_copy_of_each_hook(tmp_path: Path) -> None:
    """Legacy tilde commands must not be added again as absolute commands on upgrade."""
    home = tmp_path / "home with spaces"
    profile = home / ".claude"
    profile.mkdir(parents=True)
    fragment = json.loads((REPO / "tools/claude-code/settings.json").read_text())
    fragment["hooks"]["Stop"].append({"hooks": [{"type": "command", "command": "custom-hook"}]})
    (profile / "settings.json").write_text(json.dumps(fragment))
    result = subprocess.run(
        ["/bin/bash", str(INSTALLER)],
        capture_output=True,
        text=True,
        env=installer_env(home),
        timeout=120,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    installed = json.loads((profile / "settings.json").read_text())
    for event, groups in fragment["hooks"].items():

        def canonical(command: str) -> list[str]:
            if command.startswith("~/.claude/"):
                command = shlex.quote(str(profile)) + command[len("~/.claude") :]
            return shlex.split(command)

        expected = [canonical(hook["command"]) for group in groups for hook in group["hooks"]]
        actual = [canonical(hook["command"]) for group in installed["hooks"][event] for hook in group["hooks"]]
        assert actual == expected


def test_install_into_custom_profile_points_settings_at_that_profile(tmp_path: Path) -> None:
    home = tmp_path / "home"
    home.mkdir()
    profile = tmp_path / "custom profile's files"
    result = subprocess.run(
        ["/bin/bash", str(INSTALLER)],
        capture_output=True,
        text=True,
        env=installer_env(home, profile),
        timeout=120,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    settings = json.loads((profile / "settings.json").read_text())
    commands = [settings["statusLine"]["command"]]
    commands += [
        hook["command"] for groups in settings["hooks"].values() for group in groups for hook in group["hooks"]
    ]
    for command in commands:
        executable = Path(shlex.split(command)[0])
        assert executable.is_relative_to(profile), command
        assert executable.is_file(), command
    checked = subprocess.run(
        ["/bin/bash", str(INSTALLER), "--check"],
        capture_output=True,
        text=True,
        env=installer_env(home, profile),
        timeout=120,
        check=False,
    )
    assert checked.returncode == 0, checked.stdout + checked.stderr


def test_checkout_origin_is_listed() -> None:
    """The origin of this checkout is one repository the fragment lists.

    The fault: the fragment's single entry names some other repository — every overlay and
    /night test uses its own listed origin by construction and stays green, while the
    maintainer's own worktree gets no Edit and Write rules and /night refuses there.
    """
    origin = subprocess.run(
        ["git", "-C", str(REPO), "remote", "get-url", "origin"],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    ).stdout.strip()
    assert origin, "this checkout has no origin to compare the fragment with"
    identity = night.parse_origin_url(origin)
    assert identity is not None, f"the origin {origin!r} does not parse"
    listed = night.repositories_from_fragment(json.loads(NIGHT_FRAGMENT.read_text(encoding="utf-8")))
    assert night.repository_listed(identity, listed), f"the fragment does not list this checkout's origin {origin!r}"


def test_git_permissions_are_narrowed() -> None:
    permissions = json.loads(NIGHT_FRAGMENT.read_text())["permissions"]
    assert "Bash(git *)" not in permissions["allow"]
    assert {"Bash(git config *)", "Bash(git -c *)"} <= set(permissions["deny"])
    for command in (
        "status",
        "diff",
        "log",
        "add",
        "commit",
        "fetch",
        "merge",
        "push",
        "worktree",
        "rev-parse",
        "show",
        "branch",
    ):
        assert f"Bash(git {command} *)" in permissions["allow"]


def test_fragment_omits_ignored_write_rules() -> None:
    allow = json.loads(NIGHT_FRAGMENT.read_text())["permissions"]["allow"]
    assert not any(rule.startswith("Write(") for rule in allow)


@pytest.mark.parametrize("root", ["/", "/tmp/a)b", "/tmp/a(b", "/tmp/a*b"])
def test_unsafe_worktree_path_is_refused(root: str) -> None:
    with pytest.raises(ValueError, match="unsafe worktree path"):
        night.expand_worktree_rule(WORKTREE_EDIT, Path(root))


def test_installer_refuses_missing_scripts_before_writing(tmp_path: Path) -> None:
    import shutil

    copied = tmp_path / "kit"
    shutil.copytree(INSTALLER.parent, copied)
    home = tmp_path / "home"
    home.mkdir()
    result = subprocess.run(
        ["/bin/bash", str(copied / "install.sh")], env=installer_env(home), capture_output=True, text=True, check=False
    )
    assert result.returncode == 2
    assert "night_session.py" in result.stderr
    assert "terminal_dispatch.py" in result.stderr
    assert not (home / ".claude").exists()


def test_owner_and_name_match_exactly_host_casefolded() -> None:
    """Host case is immaterial, but repository path case can identify another repository."""
    listed = [{"host": "host.example", "owner": "team", "name": "repo"}]
    assert night.repository_listed(("HOST.EXAMPLE", "team", "repo"), listed)
    assert not night.repository_listed(("host.example", "Team", "repo"), listed)
    assert not night.repository_listed(("host.example", "team", "Repo"), listed)


def test_two_installs_in_one_second_keep_both_backups(tmp_path: Path) -> None:
    """Two different prior versions survive a timestamp collision for each night asset."""
    home = tmp_path / "home"
    home.mkdir()
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    date = bin_dir / "date"
    date.write_text("#!/bin/sh\necho 20261208-120000\n", encoding="utf-8")
    date.chmod(0o755)
    env = installer_env(home)
    env["PATH"] = f"{bin_dir}{os.pathsep}{env['PATH']}"
    installed = home / ".claude"
    assets = [installed / "commands/night.md", installed / "night-settings.json"]
    for version in ("first", "second"):
        for asset in assets:
            asset.parent.mkdir(parents=True, exist_ok=True)
            asset.write_text(version, encoding="utf-8")
        result = subprocess.run(["/bin/bash", str(INSTALLER)], env=env, capture_output=True, text=True, check=False)
        assert result.returncode == 0, result.stderr
    for asset in assets:
        backups = list(asset.parent.glob(f"{asset.name}.bak-*"))
        assert sorted(path.read_text(encoding="utf-8") for path in backups) == ["first", "second"]


def test_bare_repository_gets_no_edit_grant_and_no_dispatch(
    workspace: SimpleNamespace, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """A listed origin in a bare repository grants no worktree permission and opens no terminal."""
    import shutil

    bare = tmp_path / "bare.git"
    subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(bare), "remote", "add", "origin", LISTED_ORIGIN_SSH], check=True)
    result = run_night(workspace, "hello", cwd=bare)
    assert result.returncode == 0, result.stderr
    allow = recorded_overlay(workspace)["permissions"]["allow"]

    profile = tmp_path / "profile"
    profile.mkdir()
    shutil.copy(NIGHT_PY, profile / "night.py")
    shutil.copy(NIGHT_FRAGMENT, profile / "night-settings.json")
    monkeypatch.syspath_prepend(str(REPO / "scripts"))
    import night_session

    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(profile))
    monkeypatch.delenv("HARNESS_UNATTENDED", raising=False)
    monkeypatch.chdir(bare)
    monkeypatch.setattr(night_session, "on_macos", lambda: True)
    monkeypatch.setattr(night_session.shutil, "which", lambda _: "/fake/osascript")
    dispatched = []
    monkeypatch.setattr(night_session.terminal_dispatch, "dispatch", lambda *args: (dispatched.append(args), ""))
    status = night_session.main(["--", "hello"])
    error = capsys.readouterr().err
    assert allow == RECORDED_ALLOW and status == 2 and not dispatched and "matching checkout" in error, (
        allow,
        status,
        dispatched,
        error,
    )
