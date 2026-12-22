"""The supervisor crate skeleton and its platform leg (bead coding-harness-a6ns.10).

This file runs without Rust: it reads the crate's pinned files and the Rust tests as
text, and it drives `scripts/supervisor_leg.py` against stub `rustc` and `cargo`
programs. The binary's own contract is executed by `cargo test --locked` on each of
the three hosted platforms; the tests here prove that those Rust tests exist, that the
leg runs them, and that the leg turns red when a command or the toolchain is wrong.

It does not travel in the kit (catch-all `tests/` is `bestand`, and the crate stays
out of the kit in this slice).
"""

from __future__ import annotations

import os
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
CRATE = REPO_ROOT / "tools" / "supervisor"
LEG = REPO_ROOT / "scripts" / "supervisor_leg.py"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
import ci_gates  # noqa: E402
import supervisor_leg  # noqa: E402

BIN = "harness-supervisor"


def _toml(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


# --------------------------------------------------------------------------
# The pinned crate (criteria 1 and 2)
# --------------------------------------------------------------------------


def test_toolchain_is_pinned() -> None:
    """Criterion 1: the exact channel with both components, and nothing that moves."""
    toolchain = _toml(CRATE / "rust-toolchain.toml")
    assert set(toolchain) == {"toolchain"}, sorted(toolchain)
    pin = toolchain["toolchain"]
    assert set(pin) == {"channel", "components"}, sorted(pin)
    assert pin["channel"] == "1.100.1", pin["channel"]
    assert sorted(pin["components"]) == ["clippy", "rustfmt"], pin["components"]


def test_crate_manifest_and_lock() -> None:
    """Criterion 2: one binary, no dependency of any kind, and a lock that lists the package alone."""
    manifest = _toml(CRATE / "Cargo.toml")
    assert set(manifest) == {"package", "bin"}, f"unexpected manifest tables: {sorted(manifest)}"
    package = manifest["package"]
    assert package["name"] == BIN
    assert package["version"] == "0.1.0"
    assert package["autobins"] is False, "autobins would let a file under src/bin add a binary"
    assert manifest["bin"] == [{"name": BIN, "path": "src/main.rs"}], manifest["bin"]
    assert not (CRATE / "src" / "bin").exists(), "src/bin would hold a second binary"
    for table in ("dependencies", "dev-dependencies", "build-dependencies"):
        assert table not in manifest and table not in package, f"[{table}] must stay absent"

    lock_path = CRATE / "Cargo.lock"
    assert lock_path.is_file(), "the crate must include its lockfile"
    packages = _toml(lock_path)["package"]
    assert [p["name"] for p in packages] == [BIN], f"the lock lists more than the package: {packages}"
    assert not {"dependencies", "source", "checksum"} & set(packages[0]), packages[0]


def test_cargo_output_is_ignored() -> None:
    """A local build leaves no untracked file: `tools/supervisor/target/` is ignored."""
    done = subprocess.run(
        ["git", "check-ignore", "-q", "tools/supervisor/target/x"], cwd=REPO_ROOT, capture_output=True, check=False
    )
    assert done.returncode == 0, "tools/supervisor/target/ is not ignored"


def test_every_runners_gate_names_an_existing_crate() -> None:
    """A typo in a runners gate's workdir is red here, never a silently skipped (green) leg."""
    assert (CRATE / "Cargo.toml").is_file()
    # The committed gate list declares the platform gates: without them the loop below checks nothing.
    assert [gate["id"] for gate in ci_gates.gates() if gate["runners"]] == [
        "supervisor-platforms",
        "harness-platforms",
    ]
    for gate in ci_gates.gates():
        if gate["runners"]:
            assert (REPO_ROOT / gate["workdir"] / "Cargo.toml").is_file(), gate["workdir"]


@pytest.mark.parametrize("fault", ["dropped-platform", "no-op-command"])
def test_committed_gate_builds_on_three_platforms(fault: str) -> None:
    """Criterion 5 on the committed files, not on a fixture (phase-6 row P6-1).

    The committed gate list declares `supervisor-platforms` with all three
    hosted systems, the leg script and the crate directory, as a blocking
    gate, and the committed workflow carries its job with that matrix and
    that run line. Fault planted under STAGE2_PLANT_FAULT: the gate loses
    `windows-latest`, or its command becomes a successful no-op.
    """
    import yaml

    gate_doc = yaml.safe_load((REPO_ROOT / "decisions" / "gates.yaml").read_text(encoding="utf-8"))
    ci_doc = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8"))
    gate = next(g for g in gate_doc["gates"] if g["id"] == "supervisor-platforms")
    job = ci_doc["jobs"]["supervisor-platforms"]
    leg_step = next(step for step in job["steps"] if step.get("id") == "supervisor-platforms")
    if os.getenv("STAGE2_PLANT_FAULT") == "1":
        if fault == "dropped-platform":
            gate["runners"] = [r for r in gate["runners"] if r != "windows-latest"]
            job["strategy"]["matrix"]["os"] = list(gate["runners"])
        else:
            gate["command"] = "true"
            leg_step["run"] = "true tools/supervisor"

    assert sorted(gate["runners"]) == ["macos-latest", "ubuntu-latest", "windows-latest"]
    assert gate["command"] == "python3 scripts/supervisor_leg.py"
    assert gate["workdir"] == "tools/supervisor"
    assert gate["enforcement"] == "block"
    assert sorted(job["strategy"]["matrix"]["os"]) == ["macos-latest", "ubuntu-latest", "windows-latest"]
    assert leg_step["run"] == "python3 scripts/supervisor_leg.py tools/supervisor"
    assert "continue-on-error" not in leg_step
    assert "supervisor-platforms" in ci_doc["jobs"][ci_gates.SUMMARY_JOB]["needs"]


# --------------------------------------------------------------------------
# The binary's contract is executed in CI (criteria 3 and 4)
# --------------------------------------------------------------------------


def _rust_sources() -> tuple[str, str]:
    main_rs = (CRATE / "src" / "main.rs").read_text(encoding="utf-8")
    cli_rs = (CRATE / "tests" / "cli.rs").read_text(encoding="utf-8")
    return main_rs, cli_rs


def test_leg_runs_both_locked_commands() -> None:
    """The leg builds in release mode and tests, both `--locked`, in this order, after its two checks."""
    assert supervisor_leg.COMMANDS[2:] == (
        ("cargo", "build", "--release", "--locked"),
        ("cargo", "test", "--locked"),
    )


def test_leg_runs_format_lint_build_and_test() -> None:
    """Harness-schema-crate, criterion 12: format and lints first, and no command may write a stale lock anew."""
    assert supervisor_leg.COMMANDS[:2] == (
        ("cargo", "fmt", "--check"),
        ("cargo", "clippy", "--locked", "--all-targets", "--", "-D", "warnings"),
    )
    assert len(supervisor_leg.COMMANDS) == 4
    assert all("--locked" in command for command in supervisor_leg.COMMANDS if command[1] != "fmt")


def test_version_contract_is_run_in_ci() -> None:
    """Criterion 3: the version test exists in the built-binary integration test and the leg runs `cargo test`.

    The Rust test compares the exact bytes of both streams and the exit code; a `main`
    that ignores its arguments turns it red under `cargo test --locked`.
    """
    main_rs, cli_rs = _rust_sources()
    assert 'env!("CARGO_PKG_VERSION")' in main_rs, "the version must be the crate's own"
    assert 'env!("CARGO_BIN_EXE_harness-supervisor")' in cli_rs, "the test must start the built binary"
    assert "fn version_prints_name_and_version" in cli_rs
    assert 'assert_eq!(out.stdout, b"harness-supervisor 0.1.0\\n");' in cli_rs
    assert "assert_eq!(out.status.code(), Some(0));" in cli_rs
    assert "#[ignore" not in main_rs + cli_rs, "an ignored test is not run in CI"
    assert ("cargo", "test", "--locked") in supervisor_leg.COMMANDS


def test_refusal_contract_is_run_in_ci() -> None:
    """Criterion 4: refusals (no argument, an unknown one, extra ones, odd ones) are tested on the binary."""
    main_rs, cli_rs = _rust_sources()
    assert "ExitCode::from(2)" in main_rs, "a refusal exits 2"
    assert "std::io::stderr()" in main_rs, "the refusal goes to standard error"
    for name in (
        "no_arguments_are_refused",
        "an_unknown_argument_is_refused",
        "version_with_company_is_refused",
        "a_newline_in_an_argument_stays_one_line",
        "a_non_utf8_argument_is_refused",
    ):
        assert f"fn {name}" in cli_rs, f"the Rust test {name} is missing"
    assert "assert_eq!(out.status.code(), Some(2));" in cli_rs
    assert "text.matches('\\n').count(), 1" in cli_rs, "the refusal must be checked to be one line"
    assert "args_os()" in main_rs, "a non-UTF-8 argument must not panic the binary"
    assert "#[ignore" not in cli_rs
    assert ("cargo", "test", "--locked") in supervisor_leg.COMMANDS


# --------------------------------------------------------------------------
# The leg script, against stub rustc and cargo (no Rust needed)
# --------------------------------------------------------------------------

posix_only = pytest.mark.skipif(sys.platform == "win32", reason="the stubs are POSIX shell scripts")

_CARGO_STUB = """#!/bin/sh
echo "$(pwd -P) cargo $*" >> "$STUB_LOG"
[ -n "$HARNESS_SCHEMA_UPDATE" ] && echo "cargo $1 may write the schemas" >> "$STUB_LOG"
[ "$1" = "$STUB_FAIL" ] && exit 3
exit 0
"""
_RUSTC_STUB = """#!/bin/sh
echo "$(pwd -P) rustc $*" >> "$STUB_LOG"
echo "rustc $STUB_RUSTC (abcdef012 2026-01-01)"
"""


def _leg(tmp_path: Path, *, rustc: str = "1.100.1", fail: str = "", args: list[str] | None = None):
    """Run the leg script against stubs; return (completed process, the log lines the stubs wrote, workdir)."""
    stubs = tmp_path / "bin"
    stubs.mkdir(parents=True, exist_ok=True)
    for name, body in (("cargo", _CARGO_STUB), ("rustc", _RUSTC_STUB)):
        (stubs / name).write_text(body, encoding="utf-8")
        (stubs / name).chmod(0o755)
    workdir = tmp_path / "crate"
    workdir.mkdir(exist_ok=True)
    (workdir / "Cargo.toml").write_text('[package]\nname = "x"\n', encoding="utf-8")
    (workdir / "rust-toolchain.toml").write_text('[toolchain]\nchannel = "1.100.1"\n', encoding="utf-8")
    log = tmp_path / "log"
    log.write_text("", encoding="utf-8")
    env = {
        **os.environ,
        "PATH": f"{stubs}{os.pathsep}{os.environ['PATH']}",
        "STUB_LOG": str(log),
        "STUB_FAIL": fail,
        "STUB_RUSTC": rustc,
    }
    done = subprocess.run(
        [sys.executable, str(LEG), *([str(workdir)] if args is None else args)],
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )
    return done, log.read_text(encoding="utf-8").splitlines(), workdir


@posix_only
def test_the_leg_runs_the_toolchain_check_then_build_then_test_in_the_crate(tmp_path: Path) -> None:
    done, calls, workdir = _leg(tmp_path)
    assert done.returncode == 0, done.stderr
    here = os.path.realpath(workdir)
    assert calls == [
        f"{here} rustc --version",
        f"{here} cargo fmt --check",
        f"{here} cargo clippy --locked --all-targets -- -D warnings",
        f"{here} cargo build --release --locked",
        f"{here} cargo test --locked",
    ]
    assert "rustc 1.100.1" in done.stdout


@posix_only
def test_a_wrong_toolchain_ends_the_leg_before_any_cargo_command(tmp_path: Path) -> None:
    done, calls, _ = _leg(tmp_path, rustc="1.99.0")
    assert done.returncode != 0
    assert not [c for c in calls if " cargo " in c], calls
    assert "1.100.1" in done.stderr


@posix_only
@pytest.mark.parametrize("version", ["1.100.10", "1.100.1-nightly", "1.100.1-dev"])
def test_near_miss_toolchain_is_refused_before_cargo(tmp_path: Path, version: str) -> None:
    done, calls, _ = _leg(tmp_path, rustc=version)
    assert done.returncode == 1
    assert not any(" cargo " in call for call in calls)


def test_killed_rustc_reports_signal_and_exits_one(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys) -> None:
    workdir = tmp_path / "crate"
    workdir.mkdir()
    (workdir / "Cargo.toml").write_text("", encoding="utf-8")
    (workdir / "rust-toolchain.toml").write_text('[toolchain]\nchannel = "1.100.1"\n', encoding="utf-8")
    monkeypatch.setattr(
        supervisor_leg.subprocess, "run", lambda *a, **_kwargs: subprocess.CompletedProcess(a, -9, "", "")
    )
    assert supervisor_leg.main([str(workdir)]) == 1
    err = capsys.readouterr().err
    assert "signal" in err.lower() and "9" in err and err.count("\n") == 1


@posix_only
@pytest.mark.parametrize("hangs", ["rustc --version", "cargo clippy --locked --all-targets -- -D warnings"])
def test_a_command_that_hangs_is_stopped_and_named(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys, hangs: str
) -> None:
    """Harness-schema-crate, L2-5: the leg ends by itself and says which command did not."""
    _, _, workdir = _leg(tmp_path)
    program, verb = hangs.split()[:2]
    stub = tmp_path / "bin" / program
    first, rest = stub.read_text(encoding="utf-8").split("\n", 1)
    stub.write_text(f'{first}\n[ "$1" = "{verb}" ] && exec sleep 60\n{rest}', encoding="utf-8")
    log = tmp_path / "log"
    log.write_text("", encoding="utf-8")
    monkeypatch.setenv("PATH", f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("STUB_LOG", str(log))
    monkeypatch.setenv("STUB_FAIL", "")
    monkeypatch.setenv("STUB_RUSTC", "1.100.1")
    monkeypatch.setattr(supervisor_leg, "LIMIT_SECONDS", 1)
    assert supervisor_leg.main([str(workdir)]) == 1
    assert f"{hangs} did not end within 1 s" in capsys.readouterr().err
    assert "cargo build" not in log.read_text(encoding="utf-8")


@posix_only
def test_the_leg_never_writes_the_schemas(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Harness-schema-crate, L3-3: a variable left over from a schema update does not turn the check into a write."""
    monkeypatch.setenv("HARNESS_SCHEMA_UPDATE", "1")
    done, calls, _ = _leg(tmp_path)
    assert done.returncode == 0, done.stderr
    assert len(calls) == 5 and not [call for call in calls if "may write" in call], calls


@posix_only
def test_a_failed_rustc_shows_its_own_message(tmp_path: Path) -> None:
    """Harness-schema-crate, L2-4: the reason rustc gives reaches the log."""
    _leg(tmp_path)
    crate = tmp_path / "crate"
    (tmp_path / "bin" / "rustc").write_text("#!/bin/sh\necho 'toolchain is missing' >&2\nexit 7\n", encoding="utf-8")
    env = {**os.environ, "PATH": f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}"}
    done = subprocess.run([sys.executable, str(LEG), str(crate)], capture_output=True, text=True, env=env, check=False)
    assert done.returncode == 7
    assert "toolchain is missing" in done.stderr


@posix_only
def test_supervisor_platforms_goes_red_when_a_platform_leg_fails(tmp_path: Path) -> None:
    """The planted fault: one of the four commands fails; the leg exits non-zero and stops at it.

    A failing build followed by a passing test must still be red, and a failing test must be red.
    """
    for check in ("fmt", "clippy"):
        done, calls, _ = _leg(tmp_path / check, fail=check)
        assert done.returncode == 3, (check, done.returncode, done.stderr)
        assert calls[-1].split(" cargo ")[1].startswith(check), f"the leg went on after a failed {check}: {calls}"
    done, calls, _ = _leg(tmp_path / "build", fail="build")
    assert done.returncode == 3, (done.returncode, done.stderr)
    assert not [c for c in calls if c.endswith("cargo test --locked")], "the test ran after a failed build"
    done, calls, _ = _leg(tmp_path / "test", fail="test")
    assert done.returncode == 3, (done.returncode, done.stderr)
    assert [c for c in calls if c.endswith("cargo build --release --locked")], calls


@posix_only
@pytest.mark.parametrize("extra", [[], ["a", "b"]], ids=["no-argument", "two-arguments"])
def test_the_leg_refuses_a_bad_argument_list(tmp_path: Path, extra: list[str]) -> None:
    done, calls, _ = _leg(tmp_path, args=extra)
    assert done.returncode == 2
    assert done.stderr.count("\n") == 1 and done.stderr.startswith("supervisor_leg:"), done.stderr
    assert calls == []


@posix_only
def test_the_leg_refuses_a_directory_without_a_manifest(tmp_path: Path) -> None:
    done, calls, workdir = _leg(tmp_path)
    assert done.returncode == 0
    (workdir / "Cargo.toml").unlink()
    again = subprocess.run([sys.executable, str(LEG), str(workdir)], capture_output=True, text=True, check=False)
    assert again.returncode == 2
    assert "Cargo.toml" in again.stderr
