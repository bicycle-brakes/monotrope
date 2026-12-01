"""Tracker trust: a wrapper repository runs its own tools/bd only when trusted.

The status line (`tools/claude-code/statusline.sh`), the handover hook
(`tools/claude-code/hooks/handover.sh`) and the repository start hook
(`tools/claude-code/hooks/beads-start.sh`) decide through the shared helper
`tools/claude-code/hooks/tracker-trust.sh` — before they read the beads cache
or select any executable — whether the repository in view may run its own
tracker wrapper at all (bead coding-harness-5ane.2):

- a wrapper repository (executable `tools/bd` at the tracker root) runs it
  only when its origin URL is a literal line of
  `coding-harness/trusted-repositories` under an absolute `XDG_CONFIG_HOME`
  or `$HOME/.config`;
- an untrusted wrapper repository runs no `bd` at all — its own wrapper and
  every `bd` on the `PATH` stay uncalled — and each path reports the skip
  exactly once;
- a missing or unreadable trust list (or helper) fails closed with the
  "nicht verfügbar" report; a repository without an executable wrapper keeps
  today's behaviour.

Everything runs against sandboxes: disposable Git repositories, marker
wrappers, a recording fake `bd` on the `PATH`, isolated `TMPDIR` caches and
an isolated `HOME`. This repository's tracker and the maintainer's display
are never touched.

The subject (`tools/claude-code/`) is part of this repo and does not travel —
where it is absent, this file skips (skipif below).
"""

from __future__ import annotations

import hashlib
import json
import os
import shlex
import shutil
import subprocess
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS = REPO_ROOT / "tools" / "claude-code"
STATUSLINE = TOOLS / "statusline.sh"
HANDOVER = TOOLS / "hooks" / "handover.sh"
START = TOOLS / "hooks" / "beads-start.sh"
SCAN = TOOLS / "hooks" / "session-scan.sh"
TRUST = TOOLS / "hooks" / "tracker-trust.sh"
INSTALL = TOOLS / "install.sh"

SL_UNTRUSTED = "bd: nicht vertraut"
SL_UNAVAILABLE = "bd: Vertrauensprüfung nicht verfügbar"
HK_UNTRUSTED = "Beads nicht gelesen: Repository nicht vertraut"
HK_UNAVAILABLE = "Beads nicht gelesen: Vertrauensprüfung nicht verfügbar"
LIST_NAME = Path("coding-harness") / "trusted-repositories"
PRIME_TEXT = '{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"PRIME-KONTEXT"}}\n'

SCRIPTS = ("close_merged_beads.py", "bead_render.py", "render_beads_export.py", "check_bead_export.py")
MAIN = "coding-harness-trust-main"

RUNS_AS_ROOT = hasattr(os, "geteuid") and os.geteuid() == 0

# Skip only where tools/claude-code does not exist at all (a kit copy) or jq is missing; a single
# missing script in this repository must fail the suite, not skip it (phase-6 F-2).
_KIT_COPY = not TOOLS.is_dir()

pytestmark = pytest.mark.skipif(
    _KIT_COPY or shutil.which("jq") is None,
    reason="tools/claude-code is part of this repo and does not travel (kit probe); the scripts need jq",
)

# Recording stand-in for a repository's pinned tools/bd (test fixture, never
# this repo's tracker): every invocation lands in $BD_MARKER_LOG. The `-C
# <root>` prefix the display paths put before the verb is shifted away first —
# the log keeps the whole command line.
WRAPPER_STUB = """#!/bin/bash
printf '%s\\n' "$*" >>"${BD_MARKER_LOG:?}"
if [ "$1" = "-C" ]; then shift 2; fi
case "$1" in
  export)
    out=""
    while [ $# -gt 0 ]; do
      if [ "$1" = "-o" ]; then out=$2; fi
      shift
    done
    if [ -z "$out" ]; then echo "export: no -o target" >&2; exit 1; fi
    cp "${BEADS_STUB_RENDER:?}" "$out"
    ;;
  list)
    if [ -n "${BD_LIST_DELAY:-}" ]; then sleep "${BD_LIST_DELAY}"; fi
    if [ -n "${BD_LIST_OUTPUT:-}" ]; then cat "${BD_LIST_OUTPUT}"; fi
    ;;
  prime)
    cat "${BEADS_STUB_PRIME:?}"
    ;;
esac
exit 0
"""

# Recording fake `bd` for the PATH: any path that selects a PATH bd logs here
# (same `-C <root>` shift as the wrapper stub).
FAKE_BD = """#!/bin/bash
printf '%s\\n' "$*" >>"${FAKE_BD_LOG:?}"
if [ "$1" = "-C" ]; then shift 2; fi
case "$1" in
  list)
    if [ -n "${FAKE_BD_LIST:-}" ]; then cat "${FAKE_BD_LIST}"; fi
    ;;
esac
exit 0
"""

FAKE_LIST_JSON = json.dumps(
    {"issues": [{"id": "PB-1", "title": "Pfad-Bead", "updated_at": "2026-01-01T00:00:00Z"}]},
)
CACHE_JSON = json.dumps(
    {"issues": [{"id": "CACHE-9", "title": "CACHE-TITEL", "updated_at": "2026-01-01T00:00:00Z"}]},
)
WRAPPER_LIST_JSON = json.dumps(
    {"issues": [{"id": "TT-1", "title": "Vertrauens-Bead", "updated_at": "2026-01-01T00:00:00Z"}]},
)


def _git(cwd: Path, *args: str) -> str:
    erg = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=120, check=False)
    assert erg.returncode == 0, f"git {' '.join(args)} failed: {erg.stderr}"
    return erg.stdout.strip()


def _commit(cwd: Path, message: str) -> str:
    erg = subprocess.run(
        [
            "git",
            "-c",
            "user.email=test@example.invalid",
            "-c",
            "user.name=Test",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "--allow-empty",
            "-m",
            message,
            "--quiet",
        ],
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert erg.returncode == 0, erg.stderr
    return _git(cwd, "rev-parse", "HEAD")


def _vertraue(base: Path, *entries: str) -> Path:
    """Writes the tracker trust list under an absolute configuration base."""
    liste = base / LIST_NAME
    liste.parent.mkdir(parents=True, exist_ok=True)
    liste.write_text("".join(entry + "\n" for entry in entries), encoding="utf-8")
    return liste


def _display_root(tmp_path: Path, *, name: str = "display", with_helper: bool = True) -> Path:
    """An installed-layout copy: statusline.sh plus the hooks beside it."""
    root = tmp_path / name
    (root / "hooks").mkdir(parents=True)
    for src, dst in ((STATUSLINE, root / "statusline.sh"), (HANDOVER, root / "hooks" / "handover.sh")):
        dst.write_bytes(src.read_bytes())
        dst.chmod(0o755)
    if with_helper:
        helper = root / "hooks" / "tracker-trust.sh"
        helper.write_bytes(TRUST.read_bytes())
        helper.chmod(0o755)
    return root


def _tmpdir(tmp_path: Path, name: str) -> Path:
    tmpdir = tmp_path / f"tmp-{name}"
    tmpdir.mkdir(parents=True, exist_ok=True)
    return tmpdir


def _cache_file(tmpdir: Path, beads_root: Path) -> Path:
    """The status line's cache path: shasum (SHA-1) of the root, 12 characters."""
    key = hashlib.sha1(str(beads_root).encode()).hexdigest()[:12]
    return tmpdir / "claude-statusline" / f"beads-{key}.json"


def _schreibe_cache(tmpdir: Path, beads_root: Path, *, alter: int = 0) -> Path:
    cache = _cache_file(tmpdir, beads_root)
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(CACHE_JSON + "\n", encoding="utf-8")
    if alter:
        past = time.time() - alter
        os.utime(cache, (past, past))
    return cache


def _base_env(home: Path, tmpdir: Path, xdg: Path | None) -> dict[str, str]:
    return {
        "HOME": str(home),
        "TMPDIR": str(tmpdir),
        "LC_ALL": "C",
        # Never let the maintainer's own configuration decide a sandbox run.
        "XDG_CONFIG_HOME": str(xdg) if xdg is not None else str(home / ".config-leer"),
    }


def _statusline(
    root: Path,
    repo: Path,
    home: Path,
    tmpdir: Path,
    xdg: Path | None,
    extra: dict[str, str] | None = None,
    marker: Path | None = None,
) -> subprocess.CompletedProcess[str]:
    payload = {
        "workspace": {"current_dir": str(repo), "project_dir": str(repo)},
        "model": {"display_name": "Testmodell"},
        "session_id": "s1",
    }
    env = {**os.environ, **_base_env(home, tmpdir, xdg)}
    if extra:
        env.update(extra)
    if marker is not None:
        env["BD_MARKER_LOG"] = str(marker)
    erg = subprocess.run(
        ["bash", str(root / "statusline.sh")],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env=env,
        cwd=str(repo),
        timeout=60,
        check=False,
    )
    assert erg.returncode == 0, erg.stderr
    return erg


def _handover(
    root: Path,
    repo: Path,
    home: Path,
    tmpdir: Path,
    xdg: Path | None,
    extra: dict[str, str] | None = None,
    marker: Path | None = None,
) -> tuple[str, str]:
    payload = {"session_id": "s1", "cwd": str(repo), "source": "startup"}
    env = {**os.environ, **_base_env(home, tmpdir, xdg)}
    if extra:
        env.update(extra)
    if marker is not None:
        env["BD_MARKER_LOG"] = str(marker)
    erg = subprocess.run(
        ["bash", str(root / "hooks" / "handover.sh"), "start"],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        env=env,
        cwd=str(repo),
        timeout=60,
        check=False,
    )
    assert erg.returncode == 0, erg.stderr
    data = json.loads(erg.stdout)
    return data["systemMessage"], data["hookSpecificOutput"]["additionalContext"]


def _mini_repo(
    tmp_path: Path,
    name: str,
    *,
    wrapper: bool = True,
    origin_url: str | None = None,
) -> SimpleNamespace:
    """A disposable repository with .beads/, an origin and a marker wrapper."""
    repo = tmp_path / name
    repo.mkdir()
    (repo / ".beads").mkdir()
    _git(repo, "init", "--initial-branch=main", "--quiet")
    _git(repo, "config", "user.email", "test@example.invalid")
    _git(repo, "config", "user.name", "Test")
    (repo / "README.md").write_text("fixture\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _commit(repo, "fixture")
    # `.invalid` never resolves: the status line's background fetch stays offline.
    url = origin_url if origin_url is not None else f"https://example.invalid/fremd/{name}.git"
    if url:
        _git(repo, "remote", "add", "origin", url)
    log = tmp_path / f"wrapper-{name}.log"
    if wrapper:
        stub = repo / "tools" / "bd"
        stub.parent.mkdir(parents=True)
        stub.write_text(WRAPPER_STUB, encoding="utf-8")
        stub.chmod(0o755)
    return SimpleNamespace(repo=repo, url=url, log=log)


def _marker(log: Path) -> list[str]:
    if not log.exists():
        return []
    return log.read_text(encoding="utf-8").splitlines()


def _warte_auf_marker(log: Path, muster: str, timeout: float = 5.0) -> list[str]:
    """Polls for the asynchronous background refresh to have reached the wrapper."""
    deadline = time.monotonic() + timeout
    zeilen: list[str] = []
    while time.monotonic() < deadline:
        zeilen = _marker(log)
        if any(muster in zeile for zeile in zeilen):
            return zeilen
        time.sleep(0.05)
    return zeilen


def _ruhe(log: Path, sekunden: float = 0.6) -> list[str]:
    """Gives a wrongly started background refresh time to betray itself."""
    time.sleep(sekunden)
    return _marker(log)


def _fake_bd_bin(tmp_path: Path, *, name: str = "bin-fake-bd") -> tuple[Path, Path]:
    bin_dir = tmp_path / name
    bin_dir.mkdir(exist_ok=True)
    log = tmp_path / f"{name}.log"
    stub = bin_dir / "bd"
    stub.write_text(FAKE_BD, encoding="utf-8")
    stub.chmod(0o755)
    return bin_dir, log


def _pfad_ohne_bd(tmp_path: Path) -> str:
    """A PATH that can run all three scripts but has no `bd` anywhere."""
    bin_dir = tmp_path / "bin-ohne-bd"
    bin_dir.mkdir(exist_ok=True)
    for name in (
        "bash",
        "sh",
        "cat",
        "jq",
        "git",
        "date",
        "stat",
        "shasum",
        "cut",
        "mkdir",
        "rmdir",
        "nohup",
        "dirname",
        "basename",
        "awk",
        "perl",
        "mktemp",
        "sleep",
        "grep",
        "sed",
        "wc",
        "sort",
        "head",
        "tr",
        "rm",
        "mv",
        "ps",
        "cp",
        "python3",
        "env",
        "uname",
        "find",
        "chmod",
        "touch",
        "ls",
        "tail",
        "uniq",
        "diff",
        "cmp",
    ):
        found = shutil.which(name)
        if found:
            # A shim, not a symlink: some tools (macOS shasum) locate their
            # companions beside the path they were started as.
            shim = bin_dir / name
            shim.write_text(f'#!/bin/sh\nexec {shlex.quote(found)} "$@"\n', encoding="utf-8")
            shim.chmod(0o755)
    assert not (bin_dir / "bd").exists(), "the no-bd PATH contains a bd"
    return str(bin_dir)


def _sandbox(tmp_path: Path, *, name: str = "start", with_helper: bool = True) -> SimpleNamespace:
    """A clone with scripts, hooks, marker wrapper and a fake HOME, as in
    test_beads_start.py — plus the trust decision's own seams."""
    origin = tmp_path / f"origin-{name}"
    origin.mkdir()
    _git(origin, "init", "--initial-branch=main", "--quiet")
    _git(origin, "config", "user.email", "test@example.invalid")
    _git(origin, "config", "user.name", "Test")
    _commit(origin, "base of the fixture history")
    merged = _commit(origin, f"feat(hook): the merged work\n\nCloses-Bead: {MAIN}")

    klon = tmp_path / f"klon-{name}"
    _git(tmp_path, "clone", "--quiet", str(origin), str(klon))
    scripts = klon / "scripts"
    scripts.mkdir()
    for script in SCRIPTS:
        (scripts / script).write_bytes((REPO_ROOT / "scripts" / script).read_bytes())
    hooks_dir = klon / "tools" / "claude-code" / "hooks"
    hooks_dir.mkdir(parents=True)
    for source in (START, SCAN):
        (hooks_dir / source.name).write_bytes(source.read_bytes())
        (hooks_dir / source.name).chmod(0o755)
    if with_helper:
        helper = hooks_dir / "tracker-trust.sh"
        helper.write_bytes(TRUST.read_bytes())
        helper.chmod(0o755)
    stub = klon / "tools" / "bd"
    stub.write_text(WRAPPER_STUB, encoding="utf-8")
    stub.chmod(0o755)

    home = tmp_path / f"home-{name}"
    (home / ".claude" / "sessions").mkdir(parents=True)
    prime = tmp_path / f"prime-{name}.json"
    prime.write_text(PRIME_TEXT, encoding="utf-8")
    render = tmp_path / f"render-{name}.jsonl"
    render.write_text(json.dumps({"id": MAIN, "status": "open"}) + "\n", encoding="utf-8")
    xdg = tmp_path / f"xdg-{name}"
    xdg.mkdir()
    log = tmp_path / f"wrapper-{name}.log"

    return SimpleNamespace(
        origin=origin,
        klon=klon,
        home=home,
        hooks_dir=hooks_dir,
        log=log,
        render=render,
        prime=prime,
        xdg=xdg,
        tmpdir=_tmpdir(tmp_path, name),
        merged=merged,
    )


def _start(
    ns: SimpleNamespace,
    *,
    sid: str = "sess-a",
    source: str = "startup",
    extra: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    payload = {"session_id": sid, "hook_event_name": "SessionStart", "cwd": str(ns.klon), "source": source}
    env = {key: value for key, value in os.environ.items() if key != "BEAD_RENDER"}
    env.update(
        HOME=str(ns.home),
        CLAUDE_PROJECT_DIR=str(ns.klon),
        TMPDIR=str(ns.tmpdir),
        XDG_CONFIG_HOME=str(ns.xdg),
        BD_MARKER_LOG=str(ns.log),
        BEADS_STUB_RENDER=str(ns.render),
        BEADS_STUB_PRIME=str(ns.prime),
    )
    if extra:
        env.update(extra)
    return subprocess.run(
        ["bash", str(ns.hooks_dir / "beads-start.sh")],
        input=json.dumps(payload),
        cwd=ns.klon,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


def test_untrusted_paths_never_run_local_wrapper(tmp_path: Path) -> None:
    """Criterion 1: for an untrusted wrapper repository none of the three paths
    runs any bd — neither the repository's own wrapper (reconciliation
    included) nor one from the PATH."""
    ns = _sandbox(tmp_path, name="u1")
    _vertraue(ns.xdg, "https://github.com/andere/anders.git")  # not this origin

    erg = _start(ns)
    assert erg.returncode == 0, erg.stderr
    assert HK_UNTRUSTED in json.loads(erg.stdout)["hookSpecificOutput"]["additionalContext"]
    assert "nicht vertraut" in erg.stderr
    assert _ruhe(ns.log) == [], f"the start hook (reconciliation included) ran the wrapper: {_marker(ns.log)}"

    root = _display_root(tmp_path, name="display-u1")
    repo = _mini_repo(tmp_path, name="repo-u1")
    home = tmp_path / "home-display-u1"
    home.mkdir()
    xdg = tmp_path / "xdg-u1"
    _vertraue(xdg, "https://github.com/andere/anders.git")
    tmpdir = _tmpdir(tmp_path, "u1-display")

    erg = _statusline(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert SL_UNTRUSTED in erg.stdout
    assert _ruhe(repo.log) == [], f"the status line ran the wrapper: {_marker(repo.log)}"

    sichtbar, kontext = _handover(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert "nicht vertraut" in sichtbar
    assert HK_UNTRUSTED in kontext
    assert _ruhe(repo.log) == [], f"the handover hook ran the wrapper: {_marker(repo.log)}"


def test_trusted_paths_use_local_wrapper(tmp_path: Path) -> None:
    """Criterion 2: a trusted wrapper repository's own tools/bd serves all
    three paths — with a fake bd on the PATH that must stay uncalled, and
    without any bd on the PATH at all."""
    ns = _sandbox(tmp_path, name="t1")
    _vertraue(ns.xdg, str(ns.origin))
    bin_dir, fake_log = _fake_bd_bin(tmp_path, name="bin-t1")
    fake_extra = {"PATH": str(bin_dir) + os.pathsep + os.environ["PATH"], "FAKE_BD_LOG": str(fake_log)}

    erg = _start(ns, extra=fake_extra)
    assert erg.returncode == 0, erg.stderr
    assert "PRIME-KONTEXT" in erg.stdout
    zeilen = _warte_auf_marker(ns.log, "prime --hook-json")
    assert zeilen, "the trusted start hook never reached the wrapper"
    assert "dolt push" in zeilen and any(zeile.startswith("close ") for zeile in zeilen)
    schliesst = next(z for z in zeilen if z.startswith("close "))
    reihenfolge = zeilen.index(schliesst) < zeilen.index("dolt push") < zeilen.index("prime --hook-json")
    assert reihenfolge, f"the order broke: {zeilen}"
    assert not fake_log.exists() or fake_log.read_text().strip() == "", "the fake PATH bd was called"

    root = _display_root(tmp_path, name="display-t1")
    repo = _mini_repo(tmp_path, name="repo-t1")
    home = tmp_path / "home-display-t1"
    home.mkdir()
    xdg = tmp_path / "xdg-t1"
    _vertraue(xdg, repo.url)
    tmpdir = _tmpdir(tmp_path, "t1-display")
    antwort = tmp_path / "wrapper-antwort-t1.json"
    antwort.write_text(WRAPPER_LIST_JSON, encoding="utf-8")
    # The delayed list answer keeps the asynchronous refresh from publishing
    # while the status line still reads its stale cache.
    extra = {**fake_extra, "BD_LIST_OUTPUT": str(antwort), "BD_LIST_DELAY": "1.5"}
    _schreibe_cache(tmpdir, repo.repo, alter=60)  # stale: the refresh must fire

    erg = _statusline(root, repo.repo, home, tmpdir, xdg, extra=extra, marker=repo.log)
    assert "Vertrauens-Bead" not in erg.stdout  # the stale cached line is what shows…
    assert "CACHE-TITEL" in erg.stdout  # …and it comes from the cache, not a bd
    assert SL_UNTRUSTED not in erg.stdout and SL_UNAVAILABLE not in erg.stdout
    zeilen = _warte_auf_marker(repo.log, "list --status in_progress")
    assert zeilen, "the trusted status line never refreshed through the wrapper"
    assert not fake_log.exists() or fake_log.read_text().strip() == "", "the fake PATH bd was called"

    sichtbar, kontext = _handover(
        root, repo.repo, home, _tmpdir(tmp_path, "t1-handover"), xdg, extra=extra, marker=repo.log
    )
    assert "Vertrauens-Bead" in kontext, "the trusted handover did not read through the wrapper"
    assert "nicht vertraut" not in sichtbar
    assert not fake_log.exists() or fake_log.read_text().strip() == "", "the fake PATH bd was called"

    # And without any bd on the PATH: the wrapper alone carries all three.
    ohne = {"PATH": _pfad_ohne_bd(tmp_path), "BD_LIST_OUTPUT": str(antwort), "BD_LIST_DELAY": "1.5"}
    repo.log.unlink(missing_ok=True)
    erg = _statusline(root, repo.repo, home, _tmpdir(tmp_path, "t1-ohne"), xdg, extra=ohne, marker=repo.log)
    assert "Beads werden geladen" in erg.stdout, "without a cache the refresh is what fills it"
    assert _warte_auf_marker(repo.log, "list --status in_progress"), "without a PATH bd the wrapper was not used"

    sichtbar, kontext = _handover(root, repo.repo, home, _tmpdir(tmp_path, "t1-ohne"), xdg, extra=ohne, marker=repo.log)
    assert "Vertrauens-Bead" in kontext, "without a PATH bd the handover wrapper was not used"


def test_untrusted_wrapper_repository_runs_no_path_bd(tmp_path: Path) -> None:
    """Criterion 1: an untrusted wrapper repository reaches neither its own
    wrapper nor a recording bd on the PATH — through any of the three paths."""
    ns = _sandbox(tmp_path, name="u2")
    _vertraue(ns.xdg, "https://github.com/andere/anders.git")
    bin_dir, fake_log = _fake_bd_bin(tmp_path, name="bin-u2")
    extra = {"PATH": str(bin_dir) + os.pathsep + os.environ["PATH"], "FAKE_BD_LOG": str(fake_log)}

    erg = _start(ns, extra=extra)
    assert erg.returncode == 0, erg.stderr
    assert HK_UNTRUSTED in json.loads(erg.stdout)["hookSpecificOutput"]["additionalContext"]
    assert _ruhe(ns.log) == [] and _ruhe(fake_log) == [], "a bd ran for an untrusted repository"

    root = _display_root(tmp_path, name="display-u2")
    repo = _mini_repo(tmp_path, name="repo-u2")
    home = tmp_path / "home-display-u2"
    home.mkdir()
    xdg = tmp_path / "xdg-u2"
    _vertraue(xdg, "https://github.com/andere/anders.git")
    tmpdir = _tmpdir(tmp_path, "u2-display")

    erg = _statusline(root, repo.repo, home, tmpdir, xdg, extra=extra, marker=repo.log)
    assert SL_UNTRUSTED in erg.stdout
    assert _ruhe(repo.log) == [] and _ruhe(fake_log) == [], "a bd ran for an untrusted repository"

    sichtbar, kontext = _handover(root, repo.repo, home, tmpdir, xdg, extra=extra, marker=repo.log)
    assert HK_UNTRUSTED in kontext
    assert _ruhe(repo.log) == [] and _ruhe(fake_log) == [], "a bd ran for an untrusted repository"


def test_wrapperless_repository_keeps_todays_behavior(tmp_path: Path) -> None:
    """Criterion 3: a repository with .beads/ but no executable tools/bd keeps
    today's behaviour — the bd on the PATH decides, no trust text appears."""
    root = _display_root(tmp_path, name="display-w1")
    repo = _mini_repo(tmp_path, name="repo-w1", wrapper=False)
    home = tmp_path / "home-w1"
    home.mkdir()
    xdg = tmp_path / "xdg-w1"
    _vertraue(xdg, repo.url)  # listed or not: without a wrapper nothing changes
    bin_dir, fake_log = _fake_bd_bin(tmp_path, name="bin-w1")
    liste = tmp_path / "fake-list-w1.json"
    liste.write_text(FAKE_LIST_JSON, encoding="utf-8")
    extra = {
        "PATH": str(bin_dir) + os.pathsep + os.environ["PATH"],
        "FAKE_BD_LOG": str(fake_log),
        "FAKE_BD_LIST": str(liste),
    }
    tmpdir = _tmpdir(tmp_path, "w1-display")

    _schreibe_cache(tmpdir, repo.repo)  # fresh: today's status line reads it, no bd call
    erg = _statusline(root, repo.repo, home, tmpdir, xdg, extra=extra, marker=repo.log)
    assert "CACHE-TITEL" in erg.stdout
    assert SL_UNTRUSTED not in erg.stdout and SL_UNAVAILABLE not in erg.stdout
    assert _ruhe(fake_log) == [], "a fresh cache must not trigger a bd call"

    sichtbar, kontext = _handover(root, repo.repo, home, _tmpdir(tmp_path, "w1-handover"), xdg, extra=extra)
    assert "Pfad-Bead" in kontext, "today's behaviour reads the tracker through the bd on the PATH"
    assert "nicht vertraut" not in sichtbar and "nicht vertraut" not in kontext
    assert any("list --status in_progress" in zeile for zeile in _marker(fake_log)), "the PATH bd was not used"

    # The start hook without a pinned wrapper: exactly the old pinned-missing error.
    ns = _sandbox(tmp_path, name="w1-start")
    (ns.klon / "tools" / "bd").unlink()
    erg = _start(ns, extra={"PATH": _pfad_ohne_bd(tmp_path)})
    assert erg.returncode != 0
    assert "gepinnte tools/bd fehlt" in erg.stderr
    assert "nicht vertraut" not in erg.stderr and "Vertrauensprüfung" not in erg.stderr


def _drop_start_list_path(ns: SimpleNamespace) -> None:
    hook = ns.hooks_dir / "beads-start.sh"
    hook.write_text(hook.read_text().replace("(Vertrauensliste: $tt_fallback)", "(Vertrauensliste omitted)"))


def test_trust_skip_reports_once_per_path(tmp_path: Path) -> None:
    """Criterion 8: an untrusted skip is reported exactly once per path — not
    as a timeout, never silently, never repeated, and the start hook exits 0."""
    ns = _sandbox(tmp_path, name="r1")
    _vertraue(ns.xdg, "https://github.com/andere/anders.git")

    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        _drop_start_list_path(ns)
    erg = _start(ns)
    assert erg.returncode == 0, erg.stderr
    assert erg.stderr.strip().count("\n") == 0 and "Repository nicht vertraut" in erg.stderr
    assert erg.stderr.count("nicht vertraut") == 1, f"repeated: {erg.stderr}"
    assert str(ns.xdg / LIST_NAME) in erg.stderr
    data = json.loads(erg.stdout)
    kontext = data["hookSpecificOutput"]["additionalContext"]
    assert kontext.count("Repository nicht vertraut") == 1
    assert "keine Antwort" not in kontext + erg.stderr, "the skip must not read as a timeout"

    root = _display_root(tmp_path, name="display-r1")
    repo = _mini_repo(tmp_path, name="repo-r1")
    home = tmp_path / "home-display-r1"
    home.mkdir()
    xdg = tmp_path / "xdg-r1"
    _vertraue(xdg, "https://github.com/andere/anders.git")
    tmpdir = _tmpdir(tmp_path, "r1-display")

    erg = _statusline(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert erg.stdout.count(SL_UNTRUSTED) == 1, f"repeated or missing: {erg.stdout}"
    assert "keine Antwort" not in erg.stdout

    sichtbar, kontext = _handover(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert sichtbar.count("Repository nicht vertraut") == 1, f"repeated or missing: {sichtbar}"
    assert kontext.count(HK_UNTRUSTED) == 1
    assert "keine Antwort" not in sichtbar + kontext


def test_trust_decided_before_cache_read(tmp_path: Path) -> None:
    """Criterion 9: trust is decided before the beads cache is read — a
    pre-written cache of an untrusted wrapper repository is neither shown nor
    injected."""
    root = _display_root(tmp_path, name="display-c1")
    repo = _mini_repo(tmp_path, name="repo-c1")
    home = tmp_path / "home-c1"
    home.mkdir()
    xdg = tmp_path / "xdg-c1"
    _vertraue(xdg, "https://github.com/andere/anders.git")  # not this repository
    tmpdir = _tmpdir(tmp_path, "c1-display")
    _schreibe_cache(tmpdir, repo.repo)  # fresh: would be shown were trust later

    erg = _statusline(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert "CACHE-TITEL" not in erg.stdout, "a cached line of an untrusted repository was shown"
    assert SL_UNTRUSTED in erg.stdout
    assert _ruhe(repo.log) == []

    sichtbar, kontext = _handover(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert "CACHE-TITEL" not in kontext, "a cached line of an untrusted repository was injected"
    assert HK_UNTRUSTED in kontext
    assert _ruhe(repo.log) == []


@pytest.mark.parametrize(
    "fall",
    [
        "absent",
        pytest.param("unreadable", marks=pytest.mark.skipif(RUNS_AS_ROOT, reason="root reads every file")),
        "empty",
        "blank-only",
        "no-origin",
    ],
)
def test_missing_trust_inputs_fail_closed(tmp_path: Path, fall: str) -> None:
    """Criterion 4: an absent, unreadable, entry-free list or a missing origin
    never authorizes the wrapper."""
    ns = _sandbox(tmp_path, name=f"f-{fall}")
    if fall == "unreadable":
        _vertraue(ns.xdg, str(ns.origin)).chmod(0o000)
    elif fall == "empty":
        _vertraue(ns.xdg)
    elif fall == "blank-only":
        _vertraue(ns.xdg, "", "   ", "\t", "# nur ein Kommentar")

    if fall == "no-origin":
        root = _display_root(tmp_path, name=f"display-f-{fall}")
        repo = _mini_repo(tmp_path, name=f"repo-f-{fall}", origin_url="")
        home = tmp_path / f"home-display-f-{fall}"
        home.mkdir()
        xdg = tmp_path / f"xdg-f-{fall}"
        _vertraue(xdg, "irgendeine-liste")  # a list exists; the origin does not
        tmpdir = _tmpdir(tmp_path, f"f-{fall}")
        erg = _statusline(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
        assert SL_UNTRUSTED in erg.stdout
        assert _ruhe(repo.log) == [], "a missing origin authorized the wrapper"
    else:
        if os.environ.get("STAGE2_PLANT_FAULT") == "1":
            _drop_start_list_path(ns)
        erg = _start(ns)
        assert erg.returncode == 0, erg.stderr
        kontext = json.loads(erg.stdout)["hookSpecificOutput"]["additionalContext"]
        assert str(ns.xdg / LIST_NAME) in erg.stderr
        assert _marker(ns.log) == [], f"fall {fall} authorized the wrapper"
        if fall in ("absent", "unreadable"):
            assert HK_UNAVAILABLE in kontext, "a missing or unreadable list must report the check as unavailable"
        else:
            assert HK_UNTRUSTED in kontext, "an entry-free list must leave the repository untrusted"


def test_origin_matching_is_literal_and_exact(tmp_path: Path) -> None:
    """Criterion 5: only the exact origin URL line authorizes — a partial
    match or a regex metacharacter line never does; trimming does."""
    root = _display_root(tmp_path, name="display-o1")
    url = "https://example.invalid/fremd/exakt.git"
    repo = _mini_repo(tmp_path, name="repo-o1", origin_url=url)
    home = tmp_path / "home-o1"
    home.mkdir()
    xdg = tmp_path / "xdg-o1"
    tmpdir = _tmpdir(tmp_path, "o1-display")

    for falsch in (
        "https://example.invalid/fremd/exakt",  # partial (missing .git)
        "example.invalid/fremd/exakt.git",  # a substring
        "https://example\\.invalid/fremd/.*",  # regex syntax, compared literally
        "https://example.invalid/fremd/*",  # shell pattern syntax, compared literally
        "https://example.invalid/fremd/exakt.gitx",
        f"# {url}",  # commented out
    ):
        _vertraue(xdg, falsch)
        erg = _statusline(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
        assert SL_UNTRUSTED in erg.stdout, f"{falsch!r} authorized the origin"
        assert _ruhe(repo.log) == [], f"{falsch!r} ran the wrapper"

    _vertraue(xdg, f"   {url}  ")  # trimmed, then exact
    _schreibe_cache(tmpdir, repo.repo, alter=60)
    erg = _statusline(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert SL_UNTRUSTED not in erg.stdout
    assert _warte_auf_marker(repo.log, "list --status in_progress"), "the exact entry did not authorize"


def test_installed_helper_and_missing_helper(tmp_path: Path) -> None:
    """Criterion 7: the install ships the helper beside the other hooks, and a
    missing helper or an unreadable list fails closed with the unavailable
    report — never with trust, never with the untrusted text alone."""
    home = tmp_path / "home-install"
    home.mkdir()
    xdg = tmp_path / "xdg-install"
    xdg.mkdir()
    env = {**os.environ, "HOME": str(home), "XDG_CONFIG_HOME": str(xdg)}
    erg = subprocess.run(["bash", str(INSTALL)], env=env, capture_output=True, text=True, timeout=60, check=False)
    assert erg.returncode == 0, erg.stdout + erg.stderr
    helper = home / ".claude" / "hooks" / "tracker-trust.sh"
    assert helper.is_file() and os.access(helper, os.X_OK), "the install omitted the tracker-trust helper"

    # An installed-layout status line without the helper: fail closed.
    root = _display_root(tmp_path, name="display-h1", with_helper=False)
    repo = _mini_repo(tmp_path, name="repo-h1")
    home = tmp_path / "home-h1"
    home.mkdir()
    xdg = tmp_path / "xdg-h1"
    _vertraue(xdg, repo.url)  # the list would authorize — without the helper it must not
    tmpdir = _tmpdir(tmp_path, "h1-display")

    erg = _statusline(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert SL_UNAVAILABLE in erg.stdout, "a missing helper did not produce the unavailable report"
    assert SL_UNTRUSTED not in erg.stdout
    assert _ruhe(repo.log) == [], "a missing helper authorized the wrapper"

    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        hook = root / "hooks" / "handover.sh"
        hook.write_text(
            hook.read_text().replace(
                'skip="Beads nicht gelesen: Vertrauensprüfung nicht verfügbar"', 'skip="missing report"'
            )
        )
    sichtbar, kontext = _handover(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert HK_UNAVAILABLE in kontext
    assert HK_UNAVAILABLE in sichtbar
    assert HK_UNTRUSTED not in kontext
    assert _ruhe(repo.log) == []

    # An unreadable list with the helper present: the same fail-closed report.
    root = _display_root(tmp_path, name="display-h2")
    _vertraue(xdg, repo.url).chmod(0o000)
    erg = _statusline(root, repo.repo, home, tmpdir, xdg, marker=repo.log)
    assert SL_UNAVAILABLE in erg.stdout
    assert SL_UNTRUSTED not in erg.stdout
    assert _ruhe(repo.log) == []

    # Without the helper a wrapper-less repository keeps the bd on the PATH.
    root = _display_root(tmp_path, name="display-h3", with_helper=False)
    plain = _mini_repo(tmp_path, name="repo-h3", wrapper=False)
    bin_dir, fake_log = _fake_bd_bin(tmp_path, name="bin-h3")
    extra = {"PATH": str(bin_dir) + os.pathsep + os.environ["PATH"], "FAKE_BD_LOG": str(fake_log)}
    erg = _statusline(root, plain.repo, home, _tmpdir(tmp_path, "h3-display"), xdg, extra=extra)
    assert SL_UNAVAILABLE not in erg.stdout and SL_UNTRUSTED not in erg.stdout
    assert _warte_auf_marker(fake_log, "list --status in_progress"), "the PATH bd was dropped"
    sichtbar, kontext = _handover(root, plain.repo, home, _tmpdir(tmp_path, "h3-handover"), xdg, extra=extra)
    assert HK_UNAVAILABLE not in sichtbar + kontext


def test_installer_reports_missing_list_without_seeding(tmp_path: Path) -> None:
    """Criterion 7: `install.sh --check` notes an absent trust list with its
    path and the exact line to add, without drift; no install run ever
    creates or seeds the list."""
    home = tmp_path / "home-install"
    home.mkdir()
    xdg = tmp_path / "xdg-install"
    xdg.mkdir()
    liste = xdg / LIST_NAME
    env = {**os.environ, "HOME": str(home), "XDG_CONFIG_HOME": str(xdg)}
    # The installer runs from a disposable repository with an origin of its own:
    # the checkout under test need not have one.
    quelle = tmp_path / "quelle"
    shutil.copytree(TOOLS, quelle / "tools" / "claude-code")
    origin = "https://example.invalid/fremd/installer.git"
    _git(quelle, "init", "--initial-branch=main", "--quiet")
    _git(quelle, "remote", "add", "origin", origin)
    installer = quelle / "tools" / "claude-code" / "install.sh"

    erg = subprocess.run(["bash", str(installer)], env=env, capture_output=True, text=True, timeout=60, check=False)
    assert erg.returncode == 0, erg.stdout + erg.stderr
    assert not liste.exists(), "the install created or seeded the trust list"

    erg = subprocess.run(
        ["bash", str(installer), "--check"],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert erg.returncode == 0, f"the absent list alone became drift: {erg.stdout}"
    assert "Keine Tracker-Vertrauensliste" in erg.stdout
    assert str(liste) in erg.stdout, "the note does not name the list path"
    assert origin in erg.stdout, "the note does not name the exact line to add"
    assert not liste.exists(), "the check created the trust list"

    # With the list in place the note goes, and the verdict stays "in sync".
    _vertraue(xdg, origin)
    erg = subprocess.run(
        ["bash", str(installer), "--check"],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert erg.returncode == 0, erg.stdout
    assert "Keine Tracker-Vertrauensliste" not in erg.stdout


def test_relative_xdg_config_home_is_ignored(tmp_path: Path) -> None:
    """Criterion 4: a relative XDG_CONFIG_HOME is repository-controlled and
    must never decide trust — the fallback under $HOME/.config decides."""
    root = _display_root(tmp_path, name="display-x1")
    repo = _mini_repo(tmp_path, name="repo-x1")
    home = tmp_path / "home-x1"
    home.mkdir()
    # A trust list inside the repository, reachable over the relative path
    # `xdg-trick` — were the helper to honor a relative XDG_CONFIG_HOME, the
    # repository would authorize its own wrapper.
    _vertraue(repo.repo / "xdg-trick", repo.url)
    assert (repo.repo / "xdg-trick" / LIST_NAME).is_file(), "the fixture must plant the list in the repository"

    tmpdir = _tmpdir(tmp_path, "x1-display")
    erg = _statusline(root, repo.repo, home, tmpdir, None, extra={"XDG_CONFIG_HOME": "xdg-trick"}, marker=repo.log)
    assert SL_UNAVAILABLE in erg.stdout, "the relative configuration was used as the trust base"
    assert SL_UNTRUSTED not in erg.stdout
    assert _ruhe(repo.log) == [], "the repository-controlled configuration authorized its own wrapper"

    ns = _sandbox(tmp_path, name="x1")
    _vertraue(ns.klon / "xdg-trick", str(ns.origin))  # ns.klon/xdg-trick/coding-harness/trusted-repositories
    erg = _start(ns, extra={"XDG_CONFIG_HOME": "xdg-trick"})
    assert erg.returncode == 0, erg.stderr
    kontext = json.loads(erg.stdout)["hookSpecificOutput"]["additionalContext"]
    assert HK_UNAVAILABLE in kontext, "the relative configuration was used as the trust base"
    assert HK_UNTRUSTED not in kontext
    assert _ruhe(ns.log) == [], "the repository-controlled configuration ran reconciliation"


def test_bare_script_names_do_not_load_repository_helper(tmp_path: Path) -> None:
    root = _display_root(tmp_path, name="installed")
    repo = _mini_repo(tmp_path, name="shown")
    home = tmp_path / "home-bare"
    home.mkdir()
    xdg = tmp_path / "xdg-bare"
    _vertraue(xdg, "https://example.invalid/another")
    tmpdir = _tmpdir(tmp_path, "bare")
    # Both vulnerable relative paths are present in the displayed repository.
    for directory in (repo.repo, repo.repo / "hooks"):
        directory.mkdir(exist_ok=True)
        helper = directory / "tracker-trust.sh"
        helper.write_text("echo tt_state=trusted\necho tt_bd=/bin/true\n", encoding="utf-8")
    env = {**os.environ, **_base_env(home, tmpdir, xdg)}
    for script, directory, payload, expected in (
        ("statusline.sh", root, {"workspace": {"current_dir": str(repo.repo)}}, SL_UNTRUSTED),
        ("handover.sh", root / "hooks", {"cwd": str(repo.repo), "source": "startup", "session_id": "s1"}, HK_UNTRUSTED),
    ):
        env["PATH"] = str(directory) + os.pathsep + os.environ["PATH"]
        args = ["bash", script] + (["start"] if script == "handover.sh" else [])
        result = subprocess.run(
            args,
            cwd=repo.repo,
            env=env,
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        assert expected in result.stdout, result.stdout


def test_missing_start_helper_reports_xdg_path(tmp_path: Path) -> None:
    ns = _sandbox(tmp_path, name="missing-xdg", with_helper=False)
    result = _start(ns)
    assert result.returncode == 0
    assert str(ns.xdg / LIST_NAME) in result.stderr


def test_handover_untrusted_measured_text_is_fixed(tmp_path: Path) -> None:
    root = _display_root(tmp_path)
    repo = _mini_repo(tmp_path, "fixed-text")
    home = tmp_path / "home-fixed"
    home.mkdir()
    xdg = tmp_path / "xdg-fixed"
    _vertraue(xdg, "https://example.invalid/another")
    _, context = _handover(root, repo.repo, home, _tmpdir(tmp_path, "fixed"), xdg)
    line = next(line for line in context.splitlines() if HK_UNTRUSTED in line)
    assert line == HK_UNTRUSTED


@pytest.mark.parametrize("setting", [None, "", "relative", "absolute"])
def test_installer_and_helper_agree_on_list_path(tmp_path: Path, setting: str | None) -> None:
    repo = _mini_repo(tmp_path, "installer-path")
    home = tmp_path / "home-path"
    home.mkdir()
    env = {**os.environ, "HOME": str(home)}
    if setting is None:
        env.pop("XDG_CONFIG_HOME", None)
    else:
        env["XDG_CONFIG_HOME"] = str(tmp_path / "absolute") if setting == "absolute" else setting
    helper = subprocess.run(
        ["bash", str(TRUST), str(repo.repo)], env=env, capture_output=True, text=True, timeout=60, check=True
    )
    assignment = next(line for line in helper.stdout.splitlines() if line.startswith("tt_list="))
    path = shlex.split(assignment.partition("=")[2])[0]
    installer = INSTALL
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        copy = tmp_path / "installer-copy"
        shutil.copytree(TOOLS, copy)
        installer = copy / "install.sh"
        installer.write_text(
            installer.read_text().replace(
                "Keine Tracker-Vertrauensliste unter $trust_list", "Keine Tracker-Vertrauensliste"
            )
        )
    result = subprocess.run(
        ["bash", str(installer), "--check"], env=env, capture_output=True, text=True, timeout=60, check=False
    )
    assert path in result.stdout, result.stdout


def test_trust_report_details_guard(tmp_path: Path) -> None:
    ns = _sandbox(tmp_path, name="report-guard")
    _vertraue(ns.xdg, "https://example.invalid/another")
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        _drop_start_list_path(ns)
    result = _start(ns)
    assert str(ns.xdg / LIST_NAME) in result.stderr

    missing = _sandbox(tmp_path, name="report-absent")
    result = _start(missing)
    assert str(missing.xdg / LIST_NAME) in result.stderr

    root = _display_root(tmp_path, name="guard-display")
    repo = _mini_repo(tmp_path, name="guard-repo")
    home = tmp_path / "guard-home"
    home.mkdir()
    visible, context = _handover(root, repo.repo, home, _tmpdir(tmp_path, "guard"), tmp_path / "missing-xdg")
    assert HK_UNAVAILABLE in visible
    assert HK_UNAVAILABLE in context


def test_trusted_helper_without_executable_reports_unavailable(tmp_path: Path) -> None:
    root = _display_root(tmp_path, name="empty-helper")
    repo = _mini_repo(tmp_path, name="empty-helper-repo")
    home = tmp_path / "empty-helper-home"
    home.mkdir()
    xdg = tmp_path / "empty-helper-xdg"
    _vertraue(xdg, repo.url)
    (root / "hooks" / "tracker-trust.sh").write_text("echo tt_state=trusted\n")
    tmpdir = _tmpdir(tmp_path, "empty-helper")
    _schreibe_cache(tmpdir, repo.repo)
    result = _statusline(root, repo.repo, home, tmpdir, xdg)
    assert SL_UNAVAILABLE in result.stdout and "CACHE-TITEL" not in result.stdout
    visible, context = _handover(root, repo.repo, home, tmpdir, xdg)
    assert HK_UNAVAILABLE in visible and HK_UNAVAILABLE in context
    assert _ruhe(repo.log) == []


def test_wrapperless_bd_inside_the_repository_never_runs(tmp_path: Path) -> None:
    """Phase-6 F-1: a wrapper-less repository whose bd on PATH lies inside the
    repository (PATH holds a repository directory) runs no bd; the status line
    reports the trust check as unavailable."""
    root = _display_root(tmp_path, name="display-w2")
    repo = _mini_repo(tmp_path, name="repo-w2", wrapper=False)
    home = tmp_path / "home-w2"
    home.mkdir()
    xdg = tmp_path / "xdg-w2"
    bin_dir, fake_log = _fake_bd_bin(tmp_path, name="bin-w2")
    inside = repo.repo / "bin"
    inside.mkdir()
    shutil.copy2(bin_dir / "bd", inside / "bd")
    liste = tmp_path / "fake-list-w2.json"
    liste.write_text(FAKE_LIST_JSON, encoding="utf-8")
    extra = {
        "PATH": str(inside) + os.pathsep + os.environ["PATH"],
        "FAKE_BD_LOG": str(fake_log),
        "FAKE_BD_LIST": str(liste),
    }
    erg = _statusline(root, repo.repo, home, _tmpdir(tmp_path, "w2-display"), xdg, extra=extra, marker=repo.log)
    assert SL_UNAVAILABLE in erg.stdout, erg.stdout
    _sichtbar, kontext = _handover(root, repo.repo, home, _tmpdir(tmp_path, "w2-handover"), xdg, extra=extra)
    assert "Pfad-Bead" not in kontext
    assert not any("list --status in_progress" in zeile for zeile in _marker(fake_log)), "a repository bd ran"
