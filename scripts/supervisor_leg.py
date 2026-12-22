#!/usr/bin/env python3
"""supervisor_leg.py — one platform leg of a Rust workdir's CI job (`tools/supervisor`, `tools/harness`).

Usage: `python3 scripts/supervisor_leg.py <workdir>` (the generated job passes
the gate's `workdir`). Every command runs with `cwd=<workdir>`, because rustup
reads `rust-toolchain.toml` from the working directory. The leg:

1. prints `rustc --version` and fails unless it starts with `rustc <channel>`,
   the channel read from `<workdir>/rust-toolchain.toml`;
2. runs `cargo fmt --check`;
3. runs `cargo clippy --locked --all-targets -- -D warnings`: the lints a crate forbids bite only here;
4. runs `cargo build --release --locked`;
5. runs `cargo test --locked`.

Every command that reads `Cargo.lock` carries `--locked`, the first one included: without it clippy would write
a stale lock anew and the build after it would pass.

It names each command before it starts it, stops one that runs longer than
`LIMIT_SECONDS`, and stops at the first non-zero exit and returns it. A stopped command's own children may live
on; the hosted runner ends them with the job. The leg only checks: `HARNESS_SCHEMA_UPDATE`, which makes a test of
`tools/harness` write the committed schemas, never reaches a command. Standard library only; no shell. Exit 2 with a one-line refusal on standard error for a bad argument list.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tomllib
from pathlib import Path

COMMANDS: tuple[tuple[str, ...], ...] = (
    ("cargo", "fmt", "--check"),
    ("cargo", "clippy", "--locked", "--all-targets", "--", "-D", "warnings"),
    ("cargo", "build", "--release", "--locked"),
    ("cargo", "test", "--locked"),
)

# One command's limit. A whole leg took about a minute on each platform (hosted runs of 2026-12-22); without a
# limit a command that hangs would hold the job until the host's own limit of hours, and nothing would name it.
LIMIT_SECONDS = 1200


def _run(command: tuple[str, ...], workdir: Path, *, capture: bool = False) -> subprocess.CompletedProcess[str] | None:
    """Run one command under the limit; None when it could not start or did not end, with the reason printed."""
    print(f"supervisor_leg: {' '.join(command)}", flush=True)
    env = {name: value for name, value in os.environ.items() if name != "HARNESS_SCHEMA_UPDATE"}
    try:
        return subprocess.run(
            list(command),
            cwd=workdir,
            env=env,
            capture_output=capture,
            text=True,
            check=False,
            timeout=LIMIT_SECONDS,
        )
    except OSError as exc:
        print(f"supervisor_leg: cannot start {command[0]}: {exc}", file=sys.stderr)
    except subprocess.TimeoutExpired:
        print(f"supervisor_leg: {' '.join(command)} did not end within {LIMIT_SECONDS} s", file=sys.stderr)
    return None


def _refuse(message: str) -> int:
    print(f"supervisor_leg: {message}", file=sys.stderr)
    return 2


def _pinned_channel(workdir: Path) -> str:
    data = tomllib.loads((workdir / "rust-toolchain.toml").read_text(encoding="utf-8"))
    channel = data.get("toolchain", {}).get("channel")
    if not isinstance(channel, str) or not channel:
        raise ValueError("rust-toolchain.toml has no toolchain.channel")
    return channel


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        return _refuse(f"expected exactly one argument, the workdir; got {len(args)}")
    workdir = Path(args[0])
    if not (workdir / "Cargo.toml").is_file():
        return _refuse(f"{workdir} holds no Cargo.toml")
    try:
        channel = _pinned_channel(workdir)
    except (OSError, ValueError) as exc:
        print(f"supervisor_leg: cannot read the pinned channel: {exc}", file=sys.stderr)
        return 1
    seen = _run(("rustc", "--version"), workdir, capture=True)
    if seen is None:
        return 1
    print(seen.stdout.strip(), flush=True)
    if seen.returncode != 0 and seen.stderr.strip():
        print(seen.stderr.strip(), file=sys.stderr)
    if seen.returncode < 0:
        print(f"supervisor_leg: rustc terminated by signal {-seen.returncode}", file=sys.stderr)
        return 1
    if seen.returncode != 0:
        return seen.returncode
    if seen.stdout.split()[:2] != ["rustc", channel]:
        print(f"supervisor_leg: expected rustc {channel}, got {seen.stdout.strip()!r}", file=sys.stderr)
        return 1
    for command in COMMANDS:
        done = _run(command, workdir)
        if done is None:
            return 1
        if done.returncode != 0:
            return done.returncode if done.returncode > 0 else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
